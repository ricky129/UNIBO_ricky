const celle = document.querySelectorAll('.square');

celle.forEach(function (cella) {
  cella.addEventListener('click', function (event) {
    if (event.target.id in posizioni) alert('Hai cliccato: ' + event.target.id);
    else alert('Non hai cliccato una cella valida');
  });
});
