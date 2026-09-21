[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

```c
# include <stdio.h>   // Inclusione della libreria standard di input/output
# include <fcntl.h>   // Inclusione della libreria per il controllo dei file (flag per open)
# include <unistd.h>  // Inclusione della libreria per le chiamate di sistema POSIX (es. write, lseek, close)

# define BUFSIZE 128 // Definizione di una costante per la dimensione del buffer (non utilizzata in questo codice specifico, ma comune)

int main (int argc, char *argv[]) {
  // Apre il file specificato come primo argomento della riga di comando (argv[1]).
  // O_WRONLY: Apre il file in modalità sola scrittura.
  // O_TRUNC: Se il file esiste, tronca la sua dimensione a 0.
  // O_CREAT: Se il file non esiste, lo crea.
  // 0666: Permessi del file (lettura e scrittura per proprietario, gruppo e altri).
  int fdout = open(argv[1], O_WRONLY | O_TRUNC | O_CREAT, 0666); // Ho corretto i permessi a 0666 per maggiore chiarezza.

  // Scrive la stringa "ciao\n" nel file.
  // La funzione write restituisce il numero di byte scritti.
  write(fdout, "ciao\n", 5);

  // Sposta il puntatore di posizione del file a 102400 byte dall'inizio.
  // Questo crea un "buco" (hole) nel file se la posizione corrente è minore di 102400.
  // I byte tra la posizione corrente e la nuova posizione non vengono fisicamente allocati
  // sul disco fino a quando non vengono scritti.
  lseek(fdout, 102400, SEEK_SET);

  // Scrive la stringa "mare\n" nel file alla nuova posizione.
  // I byte nel "buco" verranno letti come zero se il file viene successivamente letto.
  write(fdout, "mare\n", 5);

  // Chiude il file descriptor, rilasciando le risorse associate.
  close(fdout);

  return 0; // Il programma termina con successo
}
```
