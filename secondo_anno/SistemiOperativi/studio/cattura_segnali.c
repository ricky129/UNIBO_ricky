#include <stdio.h>
#include <stdlib.h>
#include <signal.h>
#include <unistd.h>

// Funzione di fallback personalizzata (Signal Handler)
void sig_handler(int signo) {
    // Stampa del messaggio diagnostico che attesta la ricezione del segnale
    if (signo == SIGINT) {
        printf("\nsig %d: intercettato segnale di interruzione SIGINT (Ctrl+C)\n", signo);
    } else if (signo == SIGUSR1) {
        printf("\nsig %d: intercettato segnale utente SIGUSR1\n", signo);
    } else {
        printf("\nsig %d: intercettato segnale %d\n", signo, signo);
    }
    
    // Svuotiamo il buffer dello standard output per mostrare subito il messaggio a schermo
    fflush(stdout);
}

int main(void) {
    // 1. Stampa del PID del processo corrente
    printf("Processo avviato con PID: %d\n", getpid());
    fflush(stdout);

    // 2. Registrazione dell'handler per SIGINT (Ctrl+C) con controllo su SIG_ERR
    if (signal(SIGINT, sig_handler) == SIG_ERR) {
        perror("Errore nella registrazione dell'handler per SIGINT");
        return EXIT_FAILURE;
    }

    // 3. Registrazione dell'handler per SIGUSR1 con controllo su SIG_ERR
    if (signal(SIGUSR1, sig_handler) == SIG_ERR) {
        perror("Errore nella registrazione dell'handler per SIGUSR1");
        return EXIT_FAILURE;
    }

    int counter = 0;

    // 4. Ciclo principale persistente (simulazione servizio in background)
    while (1) {
        printf("waiting %d\n", counter++);
        fflush(stdout);
        sleep(1); // Sospende il processo per 1 secondo
    }

    return EXIT_SUCCESS;
}
