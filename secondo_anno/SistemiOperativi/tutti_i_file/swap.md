[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

```c
/*
 * Questo programma scambia il valore di due variabili intere
 * utilizzando i puntatori.
 */
#include <stdio.h>

/*
 * La funzione swap prende in input due puntatori a interi e
 * scambia i valori a cui puntano.
 */
void swap(int *a, int *b) {
  int tmp = *a;
  *a = *b;
  *b = tmp;
  return;
}

int main() {
  int a = 19;
  int b = 42;
  swap(&a, &b);
  printf("valore a %d\n: ", a);
  printf("valore b %d\n: ", b);
}
```
