[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

```c
/*
 * Scrivere il monitor nmeet che ha una funzione di interfaccia:
 `float nmeet(unsigned int n, float val)`
 La funzione nmeet blocca il processo chiamante fino a quando
 n processi abbiano richiamato nmeet con parametro n.

 (es due processi che hanno chiamato la nmeet con n=3 rimangono
 bloccati, quando un terzo processo chiama nmeet con n=3, i tre
 processi continuano l'esecuzione.) Il valore di ritorno di nmeet
 e' la media dei valori 'val' passati dagli n processi che hanno
 sbloccato la chiamata nmeet.

 monitor nmeet
 wa: dynarray {int nwait} .....simile ai dict python
 pe float nmeet(unsigned int n, float val):
    if n not in wa:
      wa[n].nwait = 0
    wa[n].nwait++
    if n == wa[n].nwait:
      else:
        wa[n].c.wait()
        wa[n].c.signal()
 */

```
