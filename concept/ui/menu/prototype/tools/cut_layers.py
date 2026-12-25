# /// script
# requires-python = ">=3.12,<3.13"
# dependencies = ["torch==2.7.1", "torchvision==0.22.1", "transformers", "opencv-python-headless", "pillow"]
# [[tool.uv.index]]
# url = "https://download.pytorch.org/whl/cpu"
# name = "cpu"
# explicit = true
# [tool.uv.sources]
# torch = { index = "cpu" }
# torchvision = { index = "cpu" }
# ///
"""Cut ui_menu_main_v01.png into the prototype's layers.

uv run cut_layers.py <big-lama.pt>
big-lama.pt: github.com/enesmsahin/simple-lama-inpainting, release v0.1.0
Also needs potrace (logo).
"""
import subprocess
import sys
import tempfile
from pathlib import Path

import cv2
import numpy as np
import torch
from PIL import Image
from transformers import SamModel, SamProcessor, pipeline

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parents[1] / "generated/images/ui_menu_main_v01.png"
OUT = HERE.parent / "layers"
SAM = "facebook/sam-vit-base"
DEPTH = "depth-anything/Depth-Anything-V2-Small-hf"

UI_RECTS = [
    *[(54, a, 472, b) for a, b in
      [(180, 290), (282, 372), (372, 463), (463, 553), (587, 657), (657, 726), (726, 796)]],
    (64, 50, 146, 124), (160, 60, 510, 112), (64, 162, 462, 174), (64, 562, 462, 580),
    (46, 864, 174, 900), (200, 864, 322, 900), (350, 864, 444, 900),
    (1575, 17, 1722, 86), (1281, 107, 1714, 404), (1281, 407, 1714, 635),
    (1281, 638, 1714, 835), (1310, 870, 1712, 898),
]
WATER = (610, 320, 1210, 584)
FALLS = (680, 446, 732, 516)
BOLT = (530, 160, 670, 276)
HORIZON = 331


def dilate(mask, r):
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
    return cv2.dilate(mask.astype("uint8"), k) > 0


def largest(mask):
    _, lab, stats, _ = cv2.connectedComponentsWithStats(mask.astype("uint8"))
    return lab == 1 + stats[1:, cv2.CC_STAT_AREA].argmax()


def soft(mask, sigma=0.9, inset=0.35):
    a = cv2.GaussianBlur(mask.astype("float32"), (0, 0), sigma)
    return np.clip((a - inset) / (1 - inset), 0, 1)


def ramp(n, start, end):
    return np.clip((np.arange(n) - start) / (end - start), 0, 1)


def inpaint(model, rgb, mask, scale=1.0):
    H, W = mask.shape
    h, w = (max(8, round(v * scale / 8) * 8) for v in (H, W))
    a = cv2.resize(rgb, (w, h), interpolation=cv2.INTER_AREA)
    k = cv2.resize(mask.astype("uint8"), (w, h), interpolation=cv2.INTER_NEAREST) > 0
    with torch.no_grad():
        o = model(torch.from_numpy(a).permute(2, 0, 1)[None].float() / 255,
                  torch.from_numpy(k)[None, None].float())
    o = (o[0].permute(1, 2, 0).numpy() * 255).clip(0, 255).astype("uint8")
    o = cv2.resize(o, (W, H), interpolation=cv2.INTER_CUBIC)
    s = np.maximum(cv2.GaussianBlur(mask.astype("float32"), (0, 0), 1.5), mask)[..., None]
    return (o * s + rgb * (1 - s)).astype("uint8")


class Segmenter:
    def __init__(self, image):
        self.image = image
        self.model = SamModel.from_pretrained(SAM).eval()
        self.proc = SamProcessor.from_pretrained(SAM)
        with torch.no_grad():
            self.emb = self.model.get_image_embeddings(self.proc(image, return_tensors="pt")["pixel_values"])

    def __call__(self, pos, neg=(), box=None):
        kw = dict(input_points=[[[*map(list, pos), *map(list, neg)]]],
                  input_labels=[[[1] * len(pos) + [0] * len(neg)]])
        if box:
            kw["input_boxes"] = [[box]]
        q = self.proc(self.image, return_tensors="pt", **kw)
        q.pop("pixel_values")
        prompt = {k: v for k, v in q.items() if k.startswith("input_")}
        with torch.no_grad():
            o = self.model(image_embeddings=self.emb, **prompt)
        m = self.proc.image_processor.post_process_masks(
            o.pred_masks, q["original_sizes"], q["reshaped_input_sizes"])[0][0].numpy()
        return m[int(o.iou_scores[0, 0].argmax())]


def skyline(land):
    """Top land row per column, extrapolated under the side panels."""
    H, W = land.shape
    top = np.where(land.any(0), land.argmax(0), HORIZON).astype("float32")
    top = np.minimum(top, HORIZON)
    top[:450] = np.interp(np.arange(450), [0, 449], [215, top[450]])
    top[1286:] = np.interp(np.arange(1286, W), [1286, W], [top[1284], 262])
    return top


def land_alpha(top, H):
    W = len(top)
    feather = np.interp(np.arange(W), [0, 420, 480, 1260, 1310, W], [60, 60, 1.5, 1.5, 50, 60])
    y = np.arange(H)[:, None]
    return np.clip((y - top[None]) / feather[None] + 0.5, 0, 1).astype("float32")


def save(name, rgb, alpha=None, box=None, q=94):
    img = Image.fromarray(rgb if alpha is None else np.dstack([rgb, (alpha * 255).astype("uint8")]))
    (img.crop(box) if box else img).save(OUT / f"{name}.webp", quality=q, method=6)


def logo_svg(source):
    """The hand sign of the title, traced to a vector so it can be recoloured."""
    x0, y0, x1, y1 = 66, 50, 146, 124
    g = cv2.cvtColor(source[y0:y1, x0:x1], cv2.COLOR_RGB2GRAY)
    g = cv2.resize(g, None, fx=8, fy=8, interpolation=cv2.INTER_CUBIC)
    with tempfile.TemporaryDirectory() as t:
        Image.fromarray(np.where(g > 125, 0, 255).astype("uint8")).convert("1").save(f"{t}/l.bmp")
        subprocess.run(["potrace", "-s", "-t", "60", "-a", "1.2", "-o", str(OUT / "logo.svg"), f"{t}/l.bmp"], check=True)


def main(lama_path):
    OUT.mkdir(exist_ok=True)
    lama = torch.jit.load(lama_path, map_location="cpu").eval()
    src = np.array(Image.open(SOURCE).convert("RGB"))
    H, W = src.shape[:2]
    ui = np.zeros((H, W), bool)
    for x0, y0, x1, y1 in UI_RECTS:
        ui[y0:y1, x0:x1] = True
    clean = inpaint(lama, src, ui, 0.5)
    pil = Image.fromarray(clean)

    near = np.array(pipeline("depth-estimation", model=DEPTH)(pil)["depth"]) > 112
    seg = Segmenter(pil)
    hand = largest(seg([(1130, 110), (920, 150), (980, 215), (1140, 240), (1200, 60), (1300, 20), (1000, 80), (1070, 210)],
                       box=[865, 0, 1430, 272]))
    leaves = seg([(700, 40), (780, 30), (650, 80)], box=[500, 0, 850, 125])
    land = seg([(600, 400), (1200, 450), (750, 300), (900, 600), (1230, 320)],
               [(700, 150), (1000, 300), (1240, 200), (500, 150)])
    rock = seg([(900, 790), (960, 770), (540, 850), (700, 850), (600, 740)], box=[460, 670, 1290, 909])
    water = (seg([(720, 530), (780, 540), (850, 500)], [(720, 430), (650, 450), (850, 460), (950, 530)], [630, 470, 930, 572])
             | seg([(960, 470), (900, 440), (1000, 420)], [(850, 390), (800, 450), (1050, 450)], [830, 380, 1130, 500])
             | seg([(1090, 350), (1120, 365)], [(950, 350), (1000, 310)], [1040, 328, 1200, 400]))
    falls = seg([(708, 480)], box=[685, 450, 728, 512])

    yy, xx = np.mgrid[:H, :W]
    near &= ~dilate(hand, 6)
    canopy = near & (xx < 520)
    tree = (canopy & (yy < 700)) | leaves
    ledge = largest(((near & (xx < 1260)) | rock) & (yy > 590))
    top = skyline(land & ~tree)
    ground = yy > top[None]

    band = 480
    hole = (dilate(hand, 9) | dilate(tree, 9) | dilate(ground, 5))[:band]
    hole[BOLT[1]:BOLT[3], BOLT[0]:BOLT[2]] = True
    sky = inpaint(lama, clean[:band], hole, 0.75)
    valley = clean.copy()
    valley[200:] = inpaint(lama, clean[200:], (dilate(ledge, 9) | dilate(tree, 9))[200:], 0.75)

    save("sky", sky)
    x0, y0, x1, y1 = BOLT
    diff = np.clip(clean[y0:y1, x0:x1].astype(int) - sky[y0:y1, x0:x1] - 14, 0, 255) * ~ground[y0:y1, x0:x1, None]
    edge = np.minimum(ramp(x1 - x0, 0, 14), ramp(x1 - x0, 0, 14)[::-1])[None, :, None]
    light = np.clip(diff * 1.4, 0, 255) * edge
    alpha = light.max(2, keepdims=True) / 255
    save("bolt", np.clip(light / np.maximum(alpha, 1e-3), 0, 255).astype("uint8"), alpha[..., 0])
    save("valley", valley, land_alpha(top, H))
    save("hand", clean, soft(hand) * (1 - ramp(W, 1325, 1405))[None])
    save("ledge", clean, soft(ledge) * ramp(H, 590, 650)[:, None])
    save("tree", clean, soft(tree) * (1 - ramp(H, 610, 690))[:, None])

    for name, mask, box in (("water", water & ~falls, WATER), ("falls", falls, FALLS)):
        x0, y0, x1, y1 = box
        m = mask[y0:y1, x0:x1]
        fill = cv2.inpaint(clean[y0:y1, x0:x1], (~m).astype("uint8"), 3, cv2.INPAINT_TELEA)
        save(name, fill)
        save(f"{name}-mask", np.full_like(fill, 255), cv2.GaussianBlur(cv2.erode(m.astype("float32"), np.ones((3, 3))), (0, 0), 1.6))

    save("thumb-valley", src, box=(1310, 175, 1685, 294))
    save("thumb-fire", src, box=(1309, 474, 1482, 577))
    logo_svg(src)


if __name__ == "__main__":
    main(sys.argv[1])
