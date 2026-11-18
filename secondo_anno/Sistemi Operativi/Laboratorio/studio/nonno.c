#include <linux/prctl.h>
#include <stdio.h>
#include <unistd.h>
#include <stdlib.h>
#include <sys/wait.h>
#include <sys/prctl.h>

int main () {
  prctl(PR_SET_CHILD_SUBREAPER, 1, 0, 0, 0);

  pid_t pid_figlio = fork();

  if (pid_figlio == 0) {
    prctl(PR_SET_NAME, "figlio", 0, 0, 0);
    printf("FIGLIO (PID %d): Mio padre è il nonno (PID %d).\n", getpid(), getppid());

    pid_t pid_nipote = fork();

    if (pid_nipote == 0) {
      prctl(PR_SET_NAME, "nipote", 0, 0, 0);
      printf("NIPOTE (PID %d): Mio padre è il figlio (PID %d).\n", getpid(), getppid());
      _exit(42);
    } else {
      sleep(1);
      printf("FIGLIO (PID %d): Sto per morire prima del nipote.\n", getpid());
      _exit(11);
    }
  }

  int status;
  pid_t pid_terminato;

  for (int i = 0; i < 2; i++) {
  printf("NONNO (PID %d): Mi metto in attesa sulla wait().\n", getpid());

  pid_terminato = wait(&status);

  if (WIFEXITED(status))
    printf("NONNO (PID %d): Ho ripulito il processo %d. Era terminato con stato: %d\n", getpid(), pid_terminato, WEXITSTATUS(status));
  }
}
