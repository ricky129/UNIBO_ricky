[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

```c
/*
 * Scrivere un programma che, dato un array di N interi, inverta il suo
 * contenuto senza usare un array di appoggio.
 */

#include <stdio.h>

void print_array(int *a, int n) {
    for (int i = 0; i < n; i++) {
        printf("%d ", a[i]);
    }
    printf("\n");
}

void swap(int *a, int *b) {
    int tmp = *a;
    *a = *b;
    *b = tmp;
}

void reverse_array(int *a, int n) {
    for (int i = 0; i < n/2; i++) {
        swap(&a[i], &a[n-1-i]);
    }
}

int main() {
    int a[] = {1, 2, 3, 4, 5};
    int n = sizeof(a)/sizeof(a[0]);

    printf("Array originale: ");
    print_array(a, n);

    reverse_array(a, n);

    printf("Array invertito: ");
    print_array(a, n);

    return 0;
}


```
