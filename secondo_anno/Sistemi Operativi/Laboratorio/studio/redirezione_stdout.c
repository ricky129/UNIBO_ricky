#include <stdio.h>
#include <stdlib.h>
#include <fcntl.h>
#include <unistd.h>

int main(int argc, char *argv[]) {
    // 1. Controllo preliminare sulla presenza dell'argomento
    if (argc < 2) {
        fprintf(stderr, "Uso: %s <file_di_output>\n", argv[0]);
        return 1;
    }

    // 2. Apertura del file in sola scrittura
    // O_WRONLY: sola scrittura
    // O_CREAT: crea il file se non esiste
    // O_TRUNC: azzera il contenuto se il file esiste già
    // 0666: permessi di default (rw-rw-rw- filtrati dalla umask)
    int fd = open(argv[1], O_WRONLY | O_CREAT | O_TRUNC, 0666);
    if (fd < 0) {
        perror("Errore durante l'apertura/creazione del file");
        return 1;
    }

    // 3. Redirezione dello STDOUT verso il file aperto usando dup2
    // STDOUT_FILENO è la costante standard definita in <unistd.h> (valore 1)
    if (dup2(fd, STDOUT_FILENO) < 0) {
        perror("Errore durante la dup2");
        close(fd); // Rilasciamo la risorsa prima di uscire in caso di errore
        return 1;
    }

    // 4. Chiusura del descrittore originale
    // Dopo la dup2, la casella 1 (STDOUT) punta già allo stesso file aperto.
    // Il descrittore originale 'fd' (es. 3) non serve più.
    close(fd);

    // 5. Stampa tramite printf (funzione ad alto livello della stdio)
    // Da questo momento la scrittura su stdout finisce direttamente nel file!
    printf("HELLO WORLD %d\n", 42);

    // Svuotiamo esplicitamente il buffer della stdio per garantire
    // che i byte vengano scritti nel file prima della terminazione del processo
    fflush(stdout);

    return 0;
}
