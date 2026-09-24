#include "stdio.h"
#include "unistd.h"
#include "stdlib.h"
#include "sys/wait.h"

int main(int argc, char *argv[]){
  int N = atoi(argv[1]);

  if (argc < 2) {
    fprintf(stderr, "Errore: specifica il numero di processi. Uso: %s <N>\n", argv[0]);
    return 1;
  }

  for (int i = 0; i < N; i++) {
    pid_t pid = fork();
    if (pid == 0) {
      printf("Figlio %d (PID %d): mio padre è (PID %d)\n", i + 1, getpid(), getppid());
      fflush(stdout);

      if (i == N - 1) {
        printf("Ultimo figlio %d (PID %d): capostipite della catena, inizio il ritorno del valore.\n", i + 1, getpid());
        fflush(stdout);
        _exit(i + 1);
      }
    } else {
      int status;
      pid_t child_pid = wait(&status);

      if (child_pid > 0 && WIFEXITED(status)) {
        int valore_ricevuto = WEXITSTATUS(status);
        int mia_somma = (i + 1) + valore_ricevuto;

        if (i == 0) {
          printf("Padre iniziale (PID %d): Catena completata. somma totale: %d\n", getpid(), valore_ricevuto);
          exit(0);
        } else {
          _exit(mia_somma);
        }
      }
      _exit(1);
    }
  }
}
