#include "stdio.h"
#include "stdlib.h"
#include "sys/wait.h"
#include "unistd.h"

void genera_albero(int livello, int altezza_massima) {
  if (livello >= altezza_massima) {
    char *path = "/bin/ls";
    char *args[] = {"ls", "-l", NULL};
    printf("PID %d Esecuzione di un comando esterno...\n", getpid());
    execv(path, args);
    perror("Errore execv");
    exit(1);
  }

  for (int i = 0; i < 2; i++) {
    if (fork() == 0) {
      printf("Livello %d Figlio %d Padre %d\n", livello + 1, getpid(), getppid());

      genera_albero(livello + 1, altezza_massima);
      exit(0);
    }
  }
  wait(NULL);
  wait(NULL);
}

int main(int argc, char *argv[]) {
  int N = atoi(argv[1]);

  genera_albero(0, N);
}
