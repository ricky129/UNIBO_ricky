[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

```c
/*
 * Questo programma alloca dinamicamente un array di interi e lo
 * inizializza a zero.
 */
#include <stdio.h>
#include <stdlib.h>

/*
 * La funzione genera_array alloca un array di n interi e
 * restituisce un puntatore al primo elemento.
 */
int *genera_array(int n) {
  int *a = calloc(n, sizeof(int)); // malloc ma inizializza tutti i valori di
                                   // quella memoria a zero
  return a;
}

int main() {
  int size = 0;
  int *array = NULL;
  printf("Inserisci il size desiderato:\n");
  scanf("%d", &size);
  array = genera_array(size);
  for (int i = 0; i < size; i++)
    printf("%d\t", array[i]);
  printf("\n");
  free(array); // Libera la memoria allocata dinamicamente
  return 0;
}

```
