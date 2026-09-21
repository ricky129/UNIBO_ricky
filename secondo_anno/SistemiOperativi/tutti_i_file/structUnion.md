[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

```c
#include <stdio.h>

typedef struct Data1 {
  char a;
  int b;
  short c;
} Data1;

typedef struct Data2 {
  char a;
  short c;
  int b;
} Data2;

int main() {
  printf("sizeof(Data1) = %zu\n", sizeof(Data1));
  printf("sizeof(Data2) = %zu\n", sizeof(Data2));
  return 0;
}

/**
 * I due struct hanno dimensioni diverse, perché in Data2 i campi sono ordinati in modo crescente. Questo, a basso livello,
 * consente di evitare problemi di allineamento dei dati e di ridurre il numero di operazioni di lettura/scrittura della memoria.
 */

```
