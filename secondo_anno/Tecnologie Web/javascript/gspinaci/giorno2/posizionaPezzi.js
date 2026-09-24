const posizioni = {
  // White pieces (row 1)
  a1: 'wr',
  b1: 'wn',
  c1: 'wb',
  d1: 'wq',
  e1: 'wk',
  f1: 'wb',
  g1: 'wn',
  h1: 'wr',
  // White pawns (row 2)
  a2: 'wp',
  b2: 'wp',
  c2: 'wp',
  d2: 'wp',
  e2: 'wp',
  f2: 'wp',
  g2: 'wp',
  h2: 'wp',
  // Empty rows 3, 4, 5, 6 are not explicitly stored in the initial dictionary but implicitly empty
  // Black pawns (row 7)
  a7: 'bp',
  b7: 'bp',
  c7: 'bp',
  d7: 'bp',
  e7: 'bp',
  f7: 'bp',
  g7: 'bp',
  h7: 'bp',
  // Black pieces (row 8)
  a8: 'br',
  b8: 'bn',
  c8: 'bb',
  d8: 'bq',
  e8: 'bk',
  f8: 'bb',
  g8: 'bn',
  h8: 'br',
};

function posizionaPezzi() {
  for (const [pos, pezzo] of Object.entries(posizioni)) {
    let cella = document.getElementById(pos);
    let img = document.createElement('img');
    img.src = `https://github.com/GiorgioMegrelli/chess.com-boards-and-pieces/blob/master/pieces/bases/${pezzo}.png?raw=true`;
    cella.appendChild(img);
  }
}

posizionaPezzi();
