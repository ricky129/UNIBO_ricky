[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

```c
/*
 * Questo programma stampa la dimensione in byte e l'intervallo di
 * valori per alcuni tipi di dato fondamentali in C.
 */
#include <stdio.h>
#include <float.h>
#include <limits.h>

int main() {
  printf("char %zu, min=%d, max=%d\n", sizeof(char), CHAR_MIN, CHAR_MAX);
  printf("int %zu, min=%d, max=%d\n", sizeof(int), INT_MIN, INT_MAX);
  printf("unsigned int %zu, min=%u, max=%u\n", sizeof(unsigned int), 0, UINT_MAX);
  printf("float %zu, min=%e, max=%e\n", sizeof(float), FLT_MIN, FLT_MAX);
  printf("double %zu, min=%e, max=%e\n", sizeof(double), DBL_MIN, DBL_MAX);
  return 0;
}

```
