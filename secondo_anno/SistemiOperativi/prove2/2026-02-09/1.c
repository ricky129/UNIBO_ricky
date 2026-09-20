#include <stdio.h>
#include <stdlib.h>
#include <string.h> 
#include <signal.h>

int main(){
  union {
    char s[8];
    void *p;
  } convert;
  char *s = "ABCDEFGH";
  memcpy(convert.s, s, 8);
  printf("%p\n", convert.p);
  union sigval sv;
  sv.sival_ptr = convert *p;
  sigqueue(target, SIGUSR1, &sv);
}
