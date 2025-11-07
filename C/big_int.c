#include <stdio.h>
#include <inttypes.h>

int main() {
  intmax_t a = 5000000000000000000;
  printf("intmax %" PRIdMAX "\n", a); // il processsore sostituisce e concatena lo specificatore della printf a seconda del calcolatore su cui mi trovo
  return 0;
}