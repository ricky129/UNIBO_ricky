[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

```c
/*
 * Questo programma dimostra l'uso di intmax_t per rappresentare
 * interi di grandi dimensioni in modo portabile.
 */
#include <stdio.h>
#include <inttypes.h>

int main() {
  intmax_t a = 5000000000000000000;
  /*
   * PRIdMAX è una macro definita in inttypes.h che si espande in una
   * stringa letterale che rappresenta lo specificatore di formato
   * corretto per intmax_t sulla piattaforma corrente.
   */
  printf("intmax %" PRIdMAX "\n", a); // il processsore sostituisce e concatena lo specificatore della printf a seconda del calcolatore su cui mi trovo
  return 0;
}
```
