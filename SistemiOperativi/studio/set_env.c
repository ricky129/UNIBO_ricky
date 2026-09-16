#include <stdio.h>
#include <unistd.h>
#include <stdlib.h>
#include <string.h> // Per la funzione strcmp

int main(int argc, char *argv[]) {
    // Argomenti per /usr/bin/env
    char *env_exec_argv[] = { "env", NULL };

    // Argomenti per /bin/bash
    char *bash_exec_argv[] = { "bash", NULL };

    // Vettore delle variabili d'ambiente personalizzate
    char *custom_env[] = {
        "USER=renzox",
        "PROVA=sistemi",
        "CORSO=Sistemi Operativi",
        NULL
    };

    printf("PID corrente prima di execve: %d\n", getpid());
    printf("Esecuzione del comando con ambiente personalizzato...\n\n");

    // Correggiamo l'indice controllando argv[1]
    if (argc > 1 && (strcmp(argv[1], "bash") == 0 || strcmp(argv[1], "/bin/bash") == 0)) {
        // Lancia la nuova bash con l'ambiente isolato
        execve("/bin/bash", bash_exec_argv, custom_env);
    } else {
        // Lancia /usr/bin/env di default
        execve("/usr/bin/env", env_exec_argv, custom_env);
    }

    perror("Errore execve");
    return 1;
}
