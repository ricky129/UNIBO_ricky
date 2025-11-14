#include<stdio.h>
#include<unistd.h>
#include<errno.h>

int main(int argc, char * argv[]) {
  /*
   * questo programma è un lanciatore, che non crea un
   * sottoprocesso ma lancia quello che è passato come
   * parametro. Ritorna il codice di errore del comando.
   */
  int err = execvp(argv[1], argv+1);
  printf("err = %d\n", err, errno);
  /**
   * ENOENT è un errore che indica che il comando non è
   * stato trovato (errore numero 13).
   */
  if (errno == ENOENT)
    printf("Command not found\n");
  if (err == -1)
    perror("execerr");
  /*
   * perror crea su sterr l'errore leggibile agli umani.
   */
}
