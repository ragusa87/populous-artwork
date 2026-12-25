(function (root, factory) {
  if (typeof module === 'object') module.exports = factory();
  else root.Content = factory();
})(this, () => ({
  title: 'Open Populous',
  primary: [
    { id: 'new', icon: 'sprout', label: 'New Game', hint: 'Begin a new journey as a god' },
    { id: 'load', icon: 'folder', label: 'Load Game', hint: 'Continue a saved world' },
    { id: 'sandbox', icon: 'cubes', label: 'Sandbox', hint: 'Build and experiment freely' },
    { id: 'tutorial', icon: 'cap', label: 'Tutorial', hint: 'Learn the basics of being a god' },
  ],
  secondary: [
    { id: 'options', icon: 'gear', label: 'Options' },
    { id: 'credits', icon: 'people', label: 'Credits' },
    { id: 'quit', icon: 'power', label: 'Quit' },
  ],
  resume: { image: 'layers/thumb-valley.webp', name: 'Verdant Valley', lines: ['Turn 142 • Normal', '2 hours ago'] },
  featured: [
    { image: 'layers/thumb-fire.webp', name: 'Isles of Fire', text: 'A challenging map with limited land and a restless volcano.' },
    { image: 'layers/thumb-valley.webp', name: 'Second map', text: 'Placeholder: the mock-up shows only the first of three.' },
    { image: 'layers/thumb-fire.webp', name: 'Third map', text: 'Placeholder: the mock-up shows only the first of three.' },
  ],
  news: [
    ['May 20', 'Open Populous 0.2.0 is out now'],
    ['May 12', 'New maps and modding tools'],
    ['May 04', 'Community showcase'],
  ],
  legal: ['v0.2.0', 'AGPL-3.0', 'Not affiliated with Bullfrog or EA'],
}));
