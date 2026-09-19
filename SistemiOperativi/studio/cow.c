#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/wait.h>

int var_globale = 100; // Allocata nel segmento Data

int main() {
    printf("Valore iniziale: %d (Indirizzo RAM virtuale: %p)\n", var_globale, (void*)&var_globale);

    pid_t pid = fork();

    if (pid == 0) {
        // PROCESSO FIGLIO
        // Fino a questo punto legge la stessa pagina fisica del padre (nessuna copia fisica)
        printf("[FIGLIO] Prima della scrittura: %d (Indirizzo: %p)\n", var_globale, (void*)&var_globale);
        
        // La scrittura scatena un Page Fault hardware: il Kernel crea una nuova pagina fisica per il figlio (COW)
        var_globale = 200;
        
        printf("[FIGLIO] Dopo la scrittura: %d (Indirizzo: %p)\n", var_globale, (void*)&var_globale);
        _exit(0);
    } else {
        // PROCESSO PADRE
        wait(NULL);
        // Il valore del padre è rimasto inalterato, nonostante l'indirizzo virtuale fosse lo stesso del figlio
        printf("[PADRE] Dopo la terminazione del figlio: %d (Indirizzo: %p)\n", var_globale, (void*)&var_globale);
    }
    return 0;
}
