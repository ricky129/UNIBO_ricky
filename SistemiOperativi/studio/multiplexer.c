#include <stdio.h>
#include <stdlib.h>
#include <fcntl.h>
#include <unistd.h>
#include <poll.h>

#define BUFSIZE 512

int main(int argc, char *argv[]) {
    // 1. Controllo dei parametri da riga di comando
    if (argc != 3) {
        fprintf(stderr, "Uso: %s <file_input_nonblock> <file_output>\n", argv[0]);
        return EXIT_FAILURE;
    }

    // 2. Apertura del file di input con flag di non-blocking (O_RDONLY | O_NONBLOCK)
    int fd_in = open(argv[1], O_RDONLY | O_NONBLOCK);
    if (fd_in < 0) {
        perror("Errore apertura file input (O_NONBLOCK)");
        return EXIT_FAILURE;
    }

    // 3. Apertura del file di output in sola scrittura
    int fd_out = open(argv[2], O_WRONLY | O_CREAT | O_TRUNC, 0666);
    if (fd_out < 0) {
        perror("Errore apertura file output");
        close(fd_in);
        return EXIT_FAILURE;
    }

    // 4. Configurazione della struttura pollfd per il multiplexing dell'I/O
    struct pollfd fds[2];

    // Canale 0: Standard Input (tastiera)
    fds[0].fd = STDIN_FILENO;
    fds[0].events = POLLIN;

    // Canale 1: File descriptor di input non bloccante (es. pipe nominata)
    fds[1].fd = fd_in;
    fds[1].events = POLLIN;

    char buffer[BUFSIZE];
    ssize_t nread;

    // 5. Ciclo principale di monitoraggio mediante poll()
    while (1) {
        // poll() attende indefinitamente (-1) finché un evento si verifica su almeno uno dei due descrittori
        int ret = poll(fds, 2, -1);
        if (ret < 0) {
            perror("Errore nella chiamata a poll()");
            break;
        }

        // --- CANALE 0: Evento su Standard Input (Tastiera -> File di Output) ---
        if (fds[0].revents & POLLIN) {
            nread = read(STDIN_FILENO, buffer, BUFSIZE);
            if (nread <= 0) {
                // Rilevato EOF (es. CTRL+D) o errore su STDIN
                break;
            }
            if (write(fd_out, buffer, nread) != nread) {
                perror("Errore di scrittura sul file di output");
                break;
            }
        }

        // --- CANALE 1: Evento su fd_in (Pipe/File -> Standard Output) ---
        if (fds[1].revents & (POLLIN | POLLHUP)) {
            nread = read(fd_in, buffer, BUFSIZE);
            if (nread > 0) {
                // Stampa dei dati letti dallo standard output
                if (write(STDOUT_FILENO, buffer, nread) != nread) {
                    perror("Errore di scrittura su STDOUT");
                    break;
                }
            } else if (nread == 0) {
                // Rilevata fine del file (EOF) o chiusura del canale di scrittura remoto
                break;
            } else {
                perror("Errore durante la lettura da fd_in");
                break;
            }
        }
    }

    // 6. Chiusura pulita dei descrittori di file
    close(fd_in);
    close(fd_out);

    return EXIT_SUCCESS;
}

