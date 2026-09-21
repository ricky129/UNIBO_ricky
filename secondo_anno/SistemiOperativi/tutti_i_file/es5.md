[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

```c
/*
 * Definisci una union chiamata Number che possa contenere: int i, float
 f, array di 4 char bytes. Scrivi un programma che:
 o assegni un valore a i e mostri come cambia la rappresentazione nei
 bytes; o assegni un valore a f e osservi i bytes;
 */

 #include <stddef.h>
#include<stdio.h>
 #include<string.h>
 #include<stdint.h>

 union Number {
   int32_t i;
   float f;
   unsigned char bytes[4];
 };

 // routine per stampare i bytes dalla memoria
 void print_bytes(const unsigned char *b, size_t n) { // uso un puntatore char che vada a scansionare gli indirizzi di memoria, e size_t per sapere quante volte farlo
  for (size_t k = 0; k < n; k++)
    printf("%02X ", b[k]);
  printf("\n");
 }

 int main () {
   union Number n;
   n.i = 0x01020304;
   printf("i = 0x%08X -> bytes: \n", (unsigned)n.i); // stiamo ottenendo il valore come ce lo aspettiamo (big endian) ma non stiamo leggendo direttamente in memoria (little endian).
   print_bytes(n.bytes, sizeof n.bytes); // dò per parametri il puntatore (prima cella dell'array) e la dimensione dell'array

   n.f = 1.0f; // 1.0f = 0x3F800000
   printf("f = %.6f -> bytes: ", n.f);
   print_bytes(n.bytes, sizeof n.bytes); // se leggiamo l'output al contrario otteniamo il valore in little endian
   printf("i = %d\n", n.i); // stampa il valore intero
   printf("f = %f\n", n.f); // stampa il valore float
   return 0;
 }

```
