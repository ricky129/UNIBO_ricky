input = document.querySelector('#input');
output = document.querySelector('#output');

function calculateFibonacci(event) {
  event.preventDefault();
  const n = parseInt(input.value);
  let a = 0,
    b = 1,
    sum = 0;

  for (let i = 2; i <= n; i++) {
    sum = a + b;
    a = b;
    b = sum;
  }

  output.innerHTML = sum;
}
