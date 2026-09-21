[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

```c
# include <stdio.h>
# include <fcntl.h>
# include <unistd.h>

# define BUFSIZE 128
uint8_t buf[BUFSIZE];

int main(int argc, char *argv[]) {
  int fd[2];
  pipe(fd);
  write(fd[1], "ciao\n", 5);
  ssize_t n = read(fd[0], buf, BUFSIZE);
  write(STDOUT_FILENO, buf, n);
}

```
