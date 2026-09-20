#include <stdio.h>
#include <stdlib.h>
#include <sys/types.h>
#include <signal.h>

int main(int argc, char *argv[]) {
    // 1. Controllo del numero di argomenti da riga di comando
    if (argc != 3) {
        fprintf(stderr, "Uso: %s <PID> <NUMERO_SEGNALE>\n", argv[0]);
        return EXIT_FAILURE;
    }

    // 2. Conversione degli argomenti testuali in numeri interi tramite atoi()
    pid_t pid = (pid_t)atoi(argv[1]);
    int sig = atoi(argv[2]);

    // 3. Invio del segnale tramite la system call kill() [3]
    if (kill(pid, sig) < 0) {
        // Se kill() restituisce -1, perror() legge errno e stampa
        // la diagnosi dell'errore (es. "pid: No such process") [4]
        perror("pid");
        return EXIT_FAILURE;
    }

    // In caso di successo, il programma termina in modo silenzioso (output vuoto)
    return EXIT_SUCCESS;
}
