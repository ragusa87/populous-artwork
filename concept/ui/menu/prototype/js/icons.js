(() => {
  const person = (x, y, s) => `<circle cx="${x}" cy="${y}" r="${3 * s}"/><path d="M${x - 5 * s} ${y + 11 * s}v-2a5 5 0 0 1 ${10 * s} 0v2z"/>`;
  const cube = (x, y) => `<path d="M${x} ${y}l4.6 2.3L${x} ${y + 4.7}l-4.6-2.4z"/><path d="M${x - 5} ${y + 3.2}l4.6 2.4v5l-4.6-2.5zM${x + 5} ${y + 3.2}l-4.6 2.4v5l4.6-2.5z"/>`;
  const teeth = Array.from({ length: 8 }, (_, i) => `<rect x="10" y="1.6" width="4" height="5" rx="1" transform="rotate(${i * 45} 12 12)"/>`).join('');
  const line = (d) => `<path d="${d}" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>`;
  const SHAPES = {
    sprout: '<path d="M11 19.5V13C5.500 13 2 10 1.500 4.500 7 4.500 10.500 6.500 12 10c1.500-3.500 5-5.500 10.500-5.500C22 10 18.500 13 13 13v6.500z"/><path d="M6 21.500c1-2 3.500-2.700 6-2.700s5 .7 6 2.700z"/>',
    folder: '<path d="M2 18V5.500A1.500 1.500 0 0 1 3.500 4H9l2 2.500h8.500A1.500 1.500 0 0 1 21 8v1H6.500a2 2 0 0 0-1.900 1.400z"/><path d="M6.800 10.500H23L20.500 19a1.500 1.500 0 0 1-1.400 1H3.800z"/>',
    cubes: cube(12, 1.5) + cube(6.6, 11.8) + cube(17.4, 11.8),
    cap: '<path d="M12 4L0.500 9.500 12 15l11.500-5.500z"/><path d="M5 13.200v4c2 2 4.500 2.800 7 2.800s5-.8 7-2.800v-4L12 16.600z"/><rect x="21" y="10" width="1.600" height="8" rx=".8"/>',
    gear: `<path fill-rule="evenodd" d="M12 4.500a7.500 7.500 0 1 0 0 15 7.500 7.500 0 0 0 0-15zm0 4.300a3.200 3.200 0 1 1 0 6.400 3.200 3.200 0 0 1 0-6.400z"/>${teeth}`,
    people: person(5, 8.5, 0.85) + person(19, 8.5, 0.85) + person(12, 7, 1.15),
    power: line('M12 2.500v9') + line('M6.800 5.800a8.200 8.200 0 1 0 10.400 0'),
    clock: '<circle cx="12" cy="12" r="9.500" fill="none" stroke="currentColor" stroke-width="2.200"/>' + line('M12 6.500V12l3.500 2'),
    star: '<path d="M12 1.500l3.200 7 7.600.8-5.700 5.100 1.600 7.600L12 18.100 5.300 22l1.600-7.600L1.200 9.300l7.600-.8z"/>',
    news: '<rect x="2.500" y="3" width="19" height="18" rx="2.500" fill="none" stroke="currentColor" stroke-width="2.200"/>' + line('M7 8.500h10M7 12.500h5M7 16.500h5') + '<rect x="14" y="12" width="4" height="5"/>',
    arrow: line('M3 12h17M13 5l7 7-7 7'),
    left: line('M15 5l-7 7 7 7'),
    right: line('M9 5l7 7-7 7'),
  };
  window.icon = (name) => `<svg class="icon" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">${SHAPES[name]}</svg>`;
})();
