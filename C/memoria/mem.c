#include <stdio.h>

int main() {
  int a = 5;
  int *p = &a;
  printf("variabile a: %d\n", a);
  printf("indirizzo di a: %p\n", &a);
  printf("Valore puntatore: %p\n", p);
  printf("Valore puntato: %d\n", *p);
  return 0;
}
