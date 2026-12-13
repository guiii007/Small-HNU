const paths = {
  map: '<path d="m2.5 5 6-2 7 2 6-2v16l-6 2-7-2-6 2zM8.5 3v16m7-14v16"/>',
  down: '<path d="m5 9 7 7 7-7"/>',
  moon: '<path d="M20.8 14A9 9 0 0 1 10 3.2 9 9 0 1 0 20.8 14Z"/><path d="M17 3v5m-2.5-2.5h5"/>',
  sun: '<circle cx="12" cy="12" r="4.7"/><path d="M12 1.6v2.2m0 16.4v2.2M1.6 12h2.2m16.4 0h2.2M4.6 4.6 6.2 6.2m11.6 11.6 1.6 1.6M4.6 19.4l1.6-1.6M17.8 6.2l1.6-1.6"/>',
  quiet: '<path d="M11.6 4 6 9H2.6v6H6l5.6 5ZM16 9l5.5 6M16 15l5.5-6"/>',
  sound: '<path d="M11.6 4 6 9H2.6v6H6l5.6 5ZM15 8.6q3.7 3.4 0 6.8M18.3 5.4q6.6 6.6 0 13.2"/>',
  help: '<circle cx="12" cy="12" r="9.4"/><path d="M9.4 9a2.7 2.7 0 1 1 4 2.5q-1.4.8-1.4 2.1"/><circle cx="12" cy="16.9" r=".45" fill="currentColor"/>',
  painting:
    '<rect x="2.5" y="4" width="19" height="16" rx="2.8"/><circle cx="8.3" cy="9" r="1.45"/><path d="m3 17 5-4 3 2 4.9-5.1 5.6 5.5"/>',
  box: '<path d="M12 1.9 21 7v10l-9 5.1L3 17V7zM3 7l9 5 9-5m-9 5v10M7.4 4.5l9.1 5"/>',
  temple:
    '<path d="M2 6c5 1 8-1.6 10-4 2 2.4 5 5 10 4l-3 3H5zM3 12q4 0 5-3m8 0q1 3 5 3H3Zm2 1v6m4.5-6v6m5-6v6m4.5-6v6M3 19h18M1.5 22h21"/>',
  side: '<path d="M2 20h20m-18 0V9h16v11M2 9l3-5h14l3 5zm5 4h1m3.5 0h1m3.5 0h1m-10 3h1m3.5 0h1m3.5 0h1"/>',
  layers: '<path d="m2 7 10-5 10 5-10 5zM2 12l10 5 10-5M2 17l10 5 10-5"/>',
  plus: '<path d="M12 4v16M4 12h16"/>',
  minus: '<path d="M4 12h16"/>',
  home: '<circle cx="12" cy="12" r="7.6"/><circle cx="12" cy="12" r="2.2" fill="currentColor"/><path d="M12 1v4m0 14v4M1 12h4m14 0h4"/>',
  location:
    '<path d="M19.3 10c0 5.1-7.3 11.9-7.3 11.9S4.7 15.1 4.7 10A7.3 7.3 0 1 1 19.3 10Z"/><circle cx="12" cy="10" r="2.5"/>',
  close: '<path d="m6 6 12 12M6 18 18 6"/>',
  right: '<path d="m9 5 7 7-7 7"/>',
  keys: '<rect x="1" y="5" width="22" height="14" rx="3"/><path d="M5 9h.1M9 9h.1M13 9h.1M17 9h.1M5 12h.1M9 12h.1M13 12h.1M17 12h.1M8 15h8"/>',
  link: '<path d="M6 18 18 6M6 6h12v12"/>',
}

export function icon(el, name) {
  el.innerHTML = `<svg width="24" height="24" viewBox="0 0 24 24" stroke="currentColor" fill="none" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${paths[name]}</svg>`
}
