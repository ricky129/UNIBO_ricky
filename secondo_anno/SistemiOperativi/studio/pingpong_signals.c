#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <signal.h>
#include <sys/wait.h>

#define NTURNI 5

// Flag atomica modificata dal Signal Handler
volatile sig_atomic_t sig_received = 0;

// Handler eseguito alla ricezione del segnale SIGUSR1
void handle_sigusr1(int sig) {
    (void)sig; // Silenzia il warning sul parametro non usato
    sig_received = 1;
}

int main() {
    struct sigaction sa;
    sigset_t mask, oldmask;

    // 1. Configurazione del Signal Handler con sigaction
    sa.sa_handler = handle_sigusr1;
    sigemptyset(&sa.sa_mask);
    sa.sa_flags = 0;
    if (sigaction(SIGUSR1, &sa, NULL) < 0) {
        perror("sigaction");
        exit(1);
    }

    // 2. Blocco preventivo di SIGUSR1 con sigprocmask
    // FONDAMENTALE: blocchiamo SIGUSR1 prima del fork(). Il segnale rimarrà 
    // "pendente" se inviato prima che il processo si metta in attesa.
    sigemptyset(&mask);
    sigaddset(&mask, SIGUSR1);
    if (sigprocmask(SIG_BLOCK, &mask, &oldmask) < 0) {
        perror("sigprocmask");
        exit(1);
    }

    pid_t pid = fork();

    if (pid < 0) {
        perror("fork");
        exit(1);
    }

    if (pid == 0) {
        // ==========================================
        // PROCESSO FIGLIO
        // ==========================================
        for (int i = 1; i <= NTURNI; i++) {
            // Attesa atomica del segnale tramite sigsuspend()
            while (!sig_received) {
                // sigsuspend sblocca temporaneamente SIGUSR1 e sospende il processo
                sigsuspend(&oldmask);
            }
            sig_received = 0; // Reset della flag per il turno successivo

            printf("[FIGLIO PID %d] Ricevuto via libera per il Turno %d dal Padre.\n", getpid(), i);
            sleep(1); // Simula l'esecuzione di un lavoro

            printf("[FIGLIO PID %d] Invio risposta (SIGUSR1) al Padre.\n", getpid());
            kill(getppid(), SIGUSR1); // Notifica al Padre
        }
        _exit(0);

    } else {
        // ==========================================
        // PROCESSO PADRE
        // ==========================================
        sleep(1); // Breve pausa iniziale per far avviare il figlio

        for (int i = 1; i <= NTURNI; i++) {
            printf("\n--- TURNO %d ---\n", i);
            printf("[PADRE  PID %d] Invio segnale (SIGUSR1) al Figlio PID %d...\n", getpid(), pid);
            
            kill(pid, SIGUSR1); // Invia il segnale di via libera al Figlio

            // Aspetta che il Figlio finisca il suo turno e risponda
            while (!sig_received) {
                sigsuspend(&oldmask);
            }
            sig_received = 0; // Reset della flag

            printf("[PADRE  PID %d] Il Figlio ha completato il Turno %d!\n", getpid(), i);
        }

        // Attesa della terminazione pulita del Figlio
        wait(NULL);
        printf("\nSincronizzazione completata con successo dopo %d turni!\n", NTURNI);
    }

    return 0;
}

