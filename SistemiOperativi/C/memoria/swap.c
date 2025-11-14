#include <stdio.h>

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