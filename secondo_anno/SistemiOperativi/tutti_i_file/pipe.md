[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

```c
# include <stdio.h>
# include <fcntl.h>
# include <unistd.h>
# include <stdlib.h>

int main (int argc, char *argv[]) {
  int fd[2];
  pipe(fd);
  switch (fork()) {
    case 0:
    dup2(fd[1], STDOUT_FILENO);
    // comandi del nuovo processo ma non ancora del nuovo
    // eseguibile, in questa fase posso fare trasformazioni,
    // posso aggiungere codice in futuro
    execlp("ls", "ls", NULL);
    exit(1);
    default:
    break;
    case -1: return 1;
  }
  switch (fork()) {
    case 0:
    dup2(fd[0], STDIN_FILENO);
    execlp("sort", "sort", "-r", NULL);
    exit(1);
    default:
    break;
    case -1: return 1;
  }
}

```
