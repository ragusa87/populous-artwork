"""Which unit has which movement, after the game's rules (specifications/unit-poses.md, "When the game plays each pose"). A unit gets
no movement, tool or weapon of another: the staff is the Shaman's, the fireball the Fire Warrior's, the bone the Warrior's, the book the Preacher's."""
ALL=('brave','warrior','fire','preacher','spy','wild','shaman')
T=('brave','warrior','fire','preacher'); F=(*T,'spy','shaman') # who fights (a wildman never does); T: who taunts
POSE=dict(cast=('shaman',),throw=('fire',),preach=('preacher',),preach_raise=('preacher',),preach_hold=('preacher',),preach_high=('preacher',),
 chop=('brave',),carry_walk=('brave',),carry_idle=('brave',),hammer=('brave',),scratch=('brave',),pushup=('warrior','fire'),set_fire=('spy',),eat=('wild',),drink=('wild',),
 listen=('brave','warrior','fire','spy'),hack=('brave','warrior','shaman'),strike=F,trade=F,kick=F,shoved=F,_guard=F,_step=F,_back=F,_sway=F,_duck=F,_hopback=F,_block=F,_parry=F,_catch=F,
 taunt_hide=T,taunt_wave=T,taunt_punch=T,stranded=ALL[:5],panic=ALL[:6],victory=ALL[:5]+('shaman',),pedal=ALL[:5]+('shaman',),jump=ALL[:5]+('shaman',),pray=ALL[:5]+('shaman',))
MOVE={'walk:Upright, formal':('preacher',),'jump:Two-foot stomp to flatten':('brave',),'combo:Jump: leap, then two-foot stomp':('brave',),'hack:Bare fists and shoulder':('brave',),'idle:Guard stance':('warrior',)}
def units(c,name,staff):
    """the units a movement is for. staff: the Shaman's own list (staff.HOLD), by name"""
    k=c['pose']+':'+c['label']
    if c.get('armed') or c.get('atk')=='W' or c.get('prop') in('arm','club','bone','sabre') and c['pose']!='hack': u=('warrior',)
    elif c['pose']=='hack' and c.get('prop'): u=('warrior',)
    elif c.get('prop')=='book': u=('preacher',)
    elif c['pose']=='_return': u=POSE.get(c['of'].split(':')[0],ALL)
    else: u=MOVE.get(k) or POSE.get(c['pose'],ALL)
    return [x for x in u if x!='shaman']+['shaman']*(name in staff)
