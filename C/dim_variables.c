#include <stdio.h>
#include <float.h>
#include <limits.h>

int main() {
  printf("char %zu, min=%d, max=%d\n", sizeof(char), CHAR_MIN, CHAR_MAX);
  printf("int %zu, min=%d, max=%d\n", sizeof(int), INT_MIN, INT_MAX);
  printf("unsigned int %zu, min=%d, max=%d\n", sizeof(unsigned int), 0, UINT_MAX);
  printf("float %zu, min=%f, max=%f\n", sizeof(float), FLT_MIN, FLT_MAX);
  //printf("double %zu, min=%f, max=%f\n", sizeof(double), CHAR_MIN, CHAR_MAX);
  return 0;
}
