#include <stdio.h>
#include <stdlib.h>
#include <fcntl.h>
#include <unistd.h>
#include <sys/wait.h>

int main(void) {
    int fd[2]; // Array di 2 interi per i descrittori della pipe
    pid_t pid1, pid2;

    // 1. Creazione della pipe anonima
    if (pipe(fd) < 0) {
        perror("Errore nella creazione della pipe");
        exit(EXIT_FAILURE);
    }

    // 2. Primo Figlio (ls)
    pid1 = fork();
    if (pid1 < 0) {
        perror("Errore nella prima fork");
        close(fd[0]);
        close(fd[1]);
        exit(EXIT_FAILURE);
    }

    if (pid1 == 0) {
        // Redirige lo STDOUT sul lato di SCRITTURA (fd[1])
        if (dup2(fd[1], STDOUT_FILENO) < 0) {
            perror("Errore dup2 in figlio 1 (ls)");
            exit(EXIT_FAILURE);
        }

        // Chiude entrambi i descrittori originali
        close(fd[0]);
        close(fd[1]);

        execlp("ls", "ls", NULL);
        perror("Errore execlp (ls)");
        exit(EXIT_FAILURE);
    }

    // 3. Secondo Figlio (sort -r)
    pid2 = fork();
    if (pid2 < 0) {
        perror("Errore nella seconda fork");
        close(fd[0]);
        close(fd[1]);
        exit(EXIT_FAILURE);
    }

    if (pid2 == 0) {
        // Redirige lo STDIN sul lato di LETTURA (fd[0])
        if (dup2(fd[0], STDIN_FILENO) < 0) {
            perror("Errore dup2 in figlio 2 (sort)");
            exit(EXIT_FAILURE);
        }

        // Chiude entrambi i descrittori originali
        close(fd[0]);
        close(fd[1]);

        execlp("sort", "sort", "-r", NULL);
        perror("Errore execlp (sort)");
        exit(EXIT_FAILURE);
    }

    // 4. PROCESSO PADRE
    // Chiude ENTRAMBI i lati della pipe per evitare deadlock su sort
    close(fd[0]);
    close(fd[1]);

    // 5. Attesa dei due figli
    int status;
    wait(&status);
    wait(&status);

    return 0;
}

