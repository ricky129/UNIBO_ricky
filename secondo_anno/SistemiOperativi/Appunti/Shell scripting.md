[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Sistemi operativi|← Sistemi Operativi]]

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

## File di codice sorgente collegati

> [!example] Script Bash e Shell
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/script/cat.sh|cat.sh]] — Script bash che implementa comandi base con shebang personalizzato
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/script/info.sh|info.sh]] — Script informativo su argomenti e variabili d'ambiente
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/script/saferm.sh|saferm.sh]] — Script bash per rimozione sicura di file
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/studio/permdir.sh|permdir.sh]] — Script per verifica permessi directory e file
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/C/Sciullo/esercizi_bash_Sciullo/es1.sh|Sciullo/es1.sh]] — Esercizio 1 scripting bash Sciullo
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/C/Sciullo/esercizi_bash_Sciullo/es2.sh|Sciullo/es2.sh]] — Esercizio 2 scripting bash Sciullo
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/C/Davoli/20251113/uno.sh|Davoli/uno.sh]] — Script 1 lezione Davoli (13 Nov 2025)
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/C/Davoli/20251113/due.sh|Davoli/due.sh]] — Script 2 lezione Davoli (13 Nov 2025)
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/C/Davoli/20251113/codiceProf/uno.sh|codiceProf/uno.sh]] — Codice docente script 1
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/C/Davoli/20251113/codiceProf/due.sh|codiceProf/due.sh]] — Codice docente script 2
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/C/Davoli/20251105/minish.c|minish.c]] — Mini-shell interattiva implementata in C