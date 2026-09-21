[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

```c
# include <stdio.h>
# include <unistd.h>
# include <fcntl.h>
# define VALUE 42

int main(int argc, char *argv[]) {
  int fd = open(argv[1], O_WRONLY | O_CREAT | O_TRUNC, 0666);
  // prendi il file che abbiamo aperto e duplicalo, in più,
  // se il file che era al numero destinazione era aperto,
  // in maniera atomica viene chiuso, sostiuito con un nuovo
  // file. la printf finale viene fatta su stdout, ma non è
  // più nel terminale, è diventato il file out. questo è
  // come funziona la redirect ">".2122
  dup2(fd, STDOUT_FILENO);
  close(fd);
  printf("HELLO WORLD %d\n", VALUE);
}

```
