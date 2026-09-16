#define _DEFAULT_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <fcntl.h>
#include <unistd.h>
#include <poll.h>
#include <errno.h>

#define BUFSIZE 512

int main(int argc, char *argv[]) {
    if (argc < 2) {
        fprintf(stderr, "Uso: %s <fifo1> <fifo2> ... [fifoN]\n", argv[1]);
        return EXIT_FAILURE;
    }

    int num_fifos = argc - 1;
    
    // Vettore di struct pollfd per monitorare tutte le FIFO passate da riga di comando
    struct pollfd *fds = malloc(num_fifos * sizeof(struct pollfd));
    if (fds == NULL) {
        perror("Errore allocazione memoria fds");
        return EXIT_FAILURE;
    }

    // 1. APERTURA NON BLOCCANTE DI TUTTE LE FIFO
    for (int i = 0; i < num_fifos; i++) {
        // O_RDWR evita che la read restituisca subito EOF (0) se non ci sono ancora scrittori connessi
        int fd = open(argv[i + 1], O_RDWR | O_NONBLOCK);
        if (fd < 0) {
            perror("Errore apertura FIFO (O_NONBLOCK)");
            free(fds);
            return EXIT_FAILURE;
        }

        fds[i].fd = fd;
        fds[i].events = POLLIN; // Vogliamo essere notificati quando ci sono dati in lettura
        fds[i].revents = 0;
    }

    printf("[SERVER] In ascolto su %d FIFO...\n", num_fifos);

    char buffer[BUFSIZE];

    // 2. CICLO DI MULTIPLEXING CON poll()
    while (1) {
        // poll() blocca il processo finché almeno un descrittore ha eventi
        // Passiamo timeout = -1 per attendere indefinitamente
        int ret = poll(fds, num_fifos, -1);
        if (ret < 0) {
            if (errno == EINTR) continue; // Interrotto da un segnale, riprendiamo
            perror("Errore nella poll()");
            break;
        }

        // 3. SCANSIONE DEI DESCRITTORI PRONTI
        for (int i = 0; i < num_fifos; i++) {
            // Verifichiamo se il kernel ha segnalato dati pronti in lettura (POLLIN)
            if (fds[i].revents & POLLIN) {
                ssize_t nread = read(fds[i].fd, buffer, BUFSIZE);
                
                if (nread > 0) {
                    // Stampa un prefisso identificativo della FIFO da cui provengono i dati
                    dprintf(STDOUT_FILENO, "[Da FIFO %s]: ", argv[i + 1]);
                    fflush(stdout);
		    write(STDOUT_FILENO, buffer, nread);
                } else if (nread == 0) {
                    // Gestione EOF
                    printf("[INFO] Chiusura rilevata su FIFO %s\n", argv[i + 1]);
                } else {
                    if (errno != EAGAIN && errno != EWOULDBLOCK) {
                        perror("Errore durante la lettura");
                    }
                }
            }
        }
    }

    // 4. PULIZIA E CHIUSURA DEI DESCRITTORI
    for (int i = 0; i < num_fifos; i++) {
        close(fds[i].fd);
    }
    free(fds);

    return EXIT_SUCCESS;
}

