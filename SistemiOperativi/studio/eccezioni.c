#include <stdio.h>
#include <stdlib.h>
#include <signal.h>

// 1. Handler per SIGSEGV (Segmentation Fault - Segnale 11)
void segv_handler(int signo) {
    // Stampa prescritta dal test: "sig 11" seguita dal messaggio diagnostico
    printf("sig %d: intercettata violazione di memoria (SIGSEGV)\n", signo);
    fflush(stdout);
    
    // TASSATIVO: Arresto del processo in sicurezza per prevenire il loop infinito
    exit(1);
}

// 2. Handler per SIGFPE (Floating Point Exception - Segnale 8)
void fpe_handler(int signo) {
    static int loop_count = 0;
    printf("sig %d: intercettata eccezione aritmetica (SIGFPE)\n", signo);
    fflush(stdout);
    
    loop_count++;
    // Dimostrazione della trappola hardware: se l'handler non invoca exit(),
    // l'istruzione di divisione fallimentare viene re-eseguita all'infinito dalla CPU.
    if (loop_count >= 3) {
        printf("Interruzione del ciclo infinito di SIGFPE tramite exit(1)...\n");
        fflush(stdout);
        exit(1);
    }
}

int main(int argc, char *argv[]) {
    // Registrazione dell'handler per SIGSEGV (Segmentation Fault)
    if (signal(SIGSEGV, segv_handler) == SIG_ERR) {
        perror("Errore nella registrazione dell'handler per SIGSEGV");
        return EXIT_FAILURE;
    }

    // Registrazione dell'handler per SIGFPE (Divisione per Zero)
    if (signal(SIGFPE, fpe_handler) == SIG_ERR) {
        perror("Errore nella registrazione dell'handler per SIGFPE");
        return EXIT_FAILURE;
    }

    int modalità = 1; // Default: Test SIGSEGV
    if (argc > 1) {
        modalità = atoi(argv[1]);
    }

    if (modalità == 1) {
        // --- CASO 1: Accesso a puntatore NULL (SIGSEGV) ---
        printf("Esecuzione test SIGSEGV (scrittura su puntatore NULL)...\n");
        fflush(stdout);

        int *ptr = NULL;
        *ptr = 42; // Provoca eccezione hardware di memoria
    } else if (modalità == 2) {
        // --- CASO 2: Divisione per zero (SIGFPE) ---
        printf("Esecuzione test SIGFPE (divisione per zero)...\n");
        fflush(stdout);

        volatile int a = 10;
        volatile int b = 0;
        volatile int c = a / b; // Provoca eccezione hardware aritmetica
        (void)c;
    } else {
        fprintf(stderr, "Uso: %s [1|2]\n  1: Test SIGSEGV (default)\n  2: Test SIGFPE\n", argv[0]);
        return EXIT_FAILURE;
    }

    return EXIT_SUCCESS;
}
