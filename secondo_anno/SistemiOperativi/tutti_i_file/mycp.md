[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

```c
# include <stdio.h>
# include <fcntl.h>
# include <unistd.h>

# define BUFSIZE 1024

int main (int argc, char *argv[]) {
  // file da cui leggiamo
  int fdin = open(argv[1], O_RDONLY);
  // | è l'or bit a bit, aritmetico, perché queste sono
  // maschere di bit. || è logico.
  int fdout = open(argv[2], O_WRONLY | O_CREAT | O_TRUNC, 0666);

  unsigned char buf[BUFSIZE];
  ssize_t n;
  /*
   * read e write restituiscono il numero di caratteri letti
   * o scritti. read restituisce 0 => fine del file
   */
   while ((n = read(fdin, buf, BUFSIZE)) > 0)
     write(fdout, buf, n);

   close(fdin);
   close(fdout);
}

```
