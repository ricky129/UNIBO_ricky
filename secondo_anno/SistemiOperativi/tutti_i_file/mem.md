[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

```c
/*
 * Questo programma mostra l'uso di base dei puntatori in C.
 */
#include <stdio.h>

int main() {
  int a = 5;
  int *p = &a; // p è un puntatore che contiene l'indirizzo di a
  printf("variabile a: %d\n", a);
  printf("indirizzo di a: %p\n", &a);
  printf("Valore puntatore: %p\n", p);
  printf("Valore puntato: %d\n", *p); // *p dereferenzia il puntatore, ottenendo il valore di a
  return 0;
}

```
