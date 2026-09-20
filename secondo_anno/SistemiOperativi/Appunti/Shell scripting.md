Date: November 13, 2025
Prof: Sciullo
Created by: Riccardo Marchesini
Last updated time: November 13, 2025 2:37 PM

`$1` ottenere come variabile il primo parametro passato nella chiamata dello script.

``expr length $1`` lunghezza del primo parametro.

```bash
echo $$
echo $?
$?
```

Sto stampando il PID della mia shell, il valore di ritorno del mio ultimo comando, cercare di eseguire come comando il PID della mia shell (darà errore 127).

```bash
[ [ 4 -eq 4 ] ]
echo $?
```

Invoco una funzione di test, in questo caso 4 = 4, e stampo il risultato (0).

```bash
[ [ -d dir ] ]
echo $?
```

Funzione di test che controlla se c’è una directory chiamata `dir`.

Si può inserire qualunque interprete dopo `#!/bin/`, anche `cat`, `rm` (può cancellare sé stesso) o un altro comando. Se non si inserisce niente viene eseguito dalla shell del sistema.