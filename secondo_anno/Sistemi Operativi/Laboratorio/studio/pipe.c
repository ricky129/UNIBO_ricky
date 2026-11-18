#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <fcntl.h>
#include <stdint.h>

#define BUFSIZE 128

// Buffer allocato globalmente della dimensione di 128 byte
uint8_t buf[BUFSIZE];

int main(void) {
    int fd[2]; // Array di 2 interi per memorizzare i descrittori della pipe

    // 1. Creazione della pipe anonima
    // fd[0] -> canale di LETTURA (read end)
    // fd[1] -> canale di SCRITTURA (write end)
    if (pipe(fd) < 0) {
        perror("Errore nella creazione della pipe");
        return 1;
    }

    // 2. Scrittura della stringa "ciao\n" (5 byte) sul descrittore di scrittura fd[1]
    ssize_t nwritten = write(fd[1], "ciao\n", 5);
    if (nwritten < 0) {
        perror("Errore durante la scrittura sulla pipe");
        close(fd[0]);
        close(fd[1]);
        return 1;
    }

    // 3. Lettura dal descrittore di lettura fd[0] nel buffer globale
    ssize_t nread = read(fd[0], buf, BUFSIZE);
    if (nread < 0) {
        perror("Errore durante la lettura dalla pipe");
        close(fd[0]);
        close(fd[1]);
        return 1;
    }

    // 4. Riversamento dei byte letti sullo STDOUT tramite syscall write
    if (write(STDOUT_FILENO, buf, nread) != nread) {
        perror("Errore durante la scrittura sullo STDOUT");
        close(fd[0]);
        close(fd[1]);
        return 1;
    }

    // 5. Chiusura pulita dei file descriptor
    close(fd[0]);
    close(fd[1]);

    return 0;
}
