#include <stdio.h>
#include <stdlib.h>
#include <signal.h>
#include <unistd.h>

// Handler esteso a 3 parametri (abilitato dal flag SA_SIGINFO)
void difensivo_handler(int signo, siginfo_t *info, void *context) {
    (void)context; // Paramentro inutilizzato, cast a void per evitare warning

    // 1. Estrazione del PID del mittente dalla struttura siginfo_t
    pid_t sender_pid = info->si_pid;

    // 2. Stampa diagnostica conforme alle specifiche dell'esame
    printf("sig %d\n", signo);
    printf("sendingpid %d\n", sender_pid);
    fflush(stdout);

    // 3. Contromisura difensiva: invio di SIGKILL (9) al processo mittente
    if (sender_pid > 0) {
        printf("[DIFESA] Contro-attacco inviato a PID %d con SIGKILL...\n", sender_pid);
        fflush(stdout);
        kill(sender_pid, SIGKILL);
    }
}

int main(void) {
    // 1. Configurazione della struttura sigaction
    struct sigaction sa;

    // Assegnazione della funzione di gestione estesa
    sa.sa_sigaction = difensivo_handler;

    // Abilitazione del flag SA_SIGINFO per ricevere la struttura siginfo_t
    sa.sa_flags = SA_SIGINFO;

    // Inizializzazione del set di segnali mascherati (nessun segnale bloccato durante l'handler)
    sigemptyset(&sa.sa_mask);

    // 2. Registrazione avanzata con sigaction()
    if (sigaction(SIGUSR1, &sa, NULL) < 0) {
        perror("Errore nella registrazione di sigaction per SIGUSR1");
        return EXIT_FAILURE;
    }

    // 3. Stampa del proprio PID
    printf("Sensore difensivo avviato con PID: %d\n", getpid());
    printf("In attesa di attacchi (inviare SIGUSR1 da un altro terminale)...\n");
    fflush(stdout);

    // 4. Ciclo di attesa perpetua tramite pause()
    while (1) {
        pause(); // Sospende il processo fino all'arrivo di un segnale
    }

    return EXIT_SUCCESS;
}

