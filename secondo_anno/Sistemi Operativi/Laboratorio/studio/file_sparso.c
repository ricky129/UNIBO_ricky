#include <stdio.h>
#include <stdlib.h>
#include <fcntl.h>
#include <unistd.h>

int main(int argc, char *argv[]) {
    // 1. Controllo preliminare sul numero di argomenti da riga di comando
    if (argc < 2) {
        fprintf(stderr, "Uso: %s <percorso_file_output>\n", argv[0]);
        return 1;
    }

    // 2. Apertura/Creazione del file in sola scrittura (O_WRONLY)
    // Se il file esiste viene azzerato (O_TRUNC), altrimenti creato (O_CREAT) con permessi 0666
    int fdout = open(argv[1], O_WRONLY | O_CREAT | O_TRUNC, 0666);
    if (fdout < 0) {
        perror("Errore durante l'apertura/creazione del file");
        return 1;
    }

    // 3. Prima operazione di scrittura all'inizio del file (offset 0)
    if (write(fdout, "ciao\n", 5) != 5) {
        perror("Errore durante la prima scrittura");
        close(fdout);
        return 1;
    }

    // 4. Riposizionamento dell'offset corrente a 102400 byte dall'inizio del file
    // La macro SEEK_SET indica che il calcolo dell'offset parte dall'inizio del file
    off_t new_offset = lseek(fdout, 102400, SEEK_SET);
    if (new_offset == (off_t)-1) {
        perror("Errore durante l'esecuzione della lseek");
        close(fdout);
        return 1;
    }

    // 5. Seconda operazione di scrittura alla nuova posizione (offset 102400)
    if (write(fdout, "mare\n", 5) != 5) {
        perror("Errore durante la seconda scrittura");
        close(fdout);
        return 1;
    }

    // 6. Chiusura corretta del file descriptor
    if (close(fdout) < 0) {
        perror("Errore durante la chiusura del file");
        return 1;
    }

    printf("File sparso '%s' creato con successo!\n", argv[1]);
    return 0;
}
