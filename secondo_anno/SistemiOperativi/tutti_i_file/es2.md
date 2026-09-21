[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

```c
/*
 * Scrivere un programma che, dato un numero intero, stampi a video
 * la sua rappresentazione binaria.
 */

#include <stdio.h>

void print_binary(int n) {
    for (int i = 31; i >= 0; i--) {
        printf("%d", (n >> i) & 1);
    }
    printf("\n");
}

int main() {
    int n = 42;
    printf("La rappresentazione binaria di %d e': ", n);
    print_binary(n);
    return 0;
}


```
