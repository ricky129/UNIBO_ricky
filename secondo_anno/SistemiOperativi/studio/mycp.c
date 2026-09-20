#include <stdio.h>
#include <stdlib.h>
#include <fcntl.h>
#include <unistd.h>

#define BUFSIZE 128

int main(int argc, char *argv[]) {
    // 1. Controllo del numero di argomenti
    if (argc != 3) {
        // Usa argv[0] per il nome dell'eseguibile
        fprintf(stderr, "Uso: %s <file_sorgente> <file_destinazione>\n", argv[0]);
        return 1;
    }

    // 2. Apertura file SORGENTE -> argv[1]
    int fdin = open(argv[1], O_RDONLY);
    if (fdin < 0) {
        perror("Errore apertura file sorgente");
        return 1;
    }

    // 3. Apertura/Creazione file DESTINAZIONE -> argv[2]
    int fdout = open(argv[2], O_WRONLY | O_CREAT | O_TRUNC, 0666);
    if (fdout < 0) {
        perror("Errore creazione/apertura file destinazione");
        close(fdin);
        return 1;
    }

    // 4. Ciclo di lettura e scrittura
    char buf[BUFSIZE];
    ssize_t nread;

    while ((nread = read(fdin, buf, BUFSIZE)) > 0) {
        if (write(fdout, buf, nread) != nread) {
            perror("Errore durante la scrittura sul file di destinazione");
            close(fdin);
            close(fdout);
            return 1;
        }
    }

    if (nread < 0) {
        perror("Errore durante la lettura dal file sorgente");
    }

    // 5. Chiusura dei file descriptor
    close(fdin);
    close(fdout);

    return (nread < 0) ? 1 : 0;
}

