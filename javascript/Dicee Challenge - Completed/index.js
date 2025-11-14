function random2() {
  var n1 = Math.floor(Math.random() * 6) + 1;
  var n2 = Math.floor(Math.random() * 6) + 1;
  console.log(n1);
  console.log(n2);
  var imagePath1 = 'images/dice' + n1 + '.png';
  var imagePath2 = 'images/dice' + n2 + '.png';
  const img1 = document.querySelector('.img1');
  const img2 = document.querySelector('.img2');
  img1.src = imagePath1;
  img2.src = imagePath2;
  return { n1, n2 };
}

function vincereEVinceremo(n1, n2) {
  const h1 = document.querySelector('#h1');
  if (n1 > n2) h1.innerHTML = 'Ha vinto player1';
  else if (n1 < n2) h1.innerHTML = 'Ha vinto player2';
  else h1.innerHTML = 'Pareggio';
}
let { n1, n2 } = random2();

vincereEVinceremo(n1, n2);
