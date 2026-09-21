[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

```c
/*
 * Scrivere un programma che stampi a video la dimensione in byte
 * dei seguenti tipi di dato: char, int, unsigned int, float, double.
 * Per ogni tipo, stampare anche il valore minimo e massimo
 * rappresentabile.
 */

#include <stdio.h>
#include <limits.h>
#include <float.h>

int main() {
    printf("Dimensione di char: %zu byte\n", sizeof(char));
    printf("Valore minimo di char: %d\n", CHAR_MIN);
    printf("Valore massimo di char: %d\n", CHAR_MAX);
    printf("\n");

    printf("Dimensione di int: %zu byte\n", sizeof(int));
    printf("Valore minimo di int: %d\n", INT_MIN);
    printf("Valore massimo di int: %d\n", INT_MAX);
    printf("\n");

    printf("Dimensione di unsigned int: %zu byte\n", sizeof(unsigned int));
    printf("Valore massimo di unsigned int: %u\n", UINT_MAX);
    printf("\n");

    printf("Dimensione di float: %zu byte\n", sizeof(float));
    printf("Valore minimo di float: %e\n", FLT_MIN);
    printf("Valore massimo di float: %e\n", FLT_MAX);
    printf("\n");

    printf("Dimensione di double: %zu byte\n", sizeof(double));
    printf("Valore minimo di double: %e\n", DBL_MIN);
    printf("Valore massimo di double: %e\n", DBL_MAX);
    printf("\n");

    return 0;
}

```
