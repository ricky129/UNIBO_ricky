const elementi = document.querySelectorAll('.CELLE');

const letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h'];
const numbers = [8, 7, 6, 5, 4, 3, 2, 1];

elementi.forEach((e, index) => {
e.textContent = "a"; //letters[index]+numbers[index];
// e.textContent = `${letters[index]}${numbers[index]}`;
})
