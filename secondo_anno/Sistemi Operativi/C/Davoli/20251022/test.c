#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/wait.h>

int main() {
    pid_t pid = fork();

    if (pid == 0) {
        // Processo FIGLIO: termina restituendo 42
        printf("Figlio: sto per uscire con codice 42\n");
        exit(42);
    } else {
        // Processo PADRE:
        int raw_status;
        
        // 1. wait() blocca il padre e riempie raw_status
        wait(&raw_status); 

        // 2. WIFEXITED controlla se è terminato normalmente
        if (WIFEXITED(raw_status)) {
            // 3. WEXITSTATUS decodifica e isola il valore (42)
            int exit_code = WEXITSTATUS(raw_status);
            printf("Padre: il figlio è terminato con codice %d\n", exit_code);
        } else {
            printf("Padre: il figlio è stato terminato da un segnale (es. crash o kill)\n");
        }
    }
    return 0;
}
