#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include <signal.h>
#include <sys/types.h>
#include <sys/wait.h>


static volatile sig_atomic_t done = 0;
static char global_cmd[8 + 1] = {0};

void server_handler(int sig, siginfo_t *info, void *context) {
    (void)sig;
    (void)context;

    memcpy(global_cmd, &info->si_value.sival_ptr, sizeof(info->si_value.sival_ptr));

    done = 1;
}

int main(int argc, char *argv[]) {
    if (argc < 2) {
        fprintf(stderr, "Uso:\n  Server: %s -s\n  Client: %s -c <pid_server> <comando>\n", argv, argv);
        return 1;
    }

    if (strcmp(argv[1], "-s") == 0) {
        printf("Server attivo con PID: %d\n", getpid());
        fflush(stdout);

        struct sigaction sa;
        sa.sa_sigaction = server_handler;
        sa.sa_flags = SA_SIGINFO; 

        if (sigaction(SIGUSR1, &sa, NULL) == -1) {
            perror("sigaction");
            return 1;
        }

        while (!done) {
            pause();
        }

        printf("Server: comando ricevuto in 1 segnale: '%s'\n", global_cmd);
        fflush(stdout);

        pid_t pid = fork();
        if (pid == 0) {
            char *exec_args[] = {global_cmd, NULL};
            execvp(global_cmd, exec_args);
            
            perror("execvp fallita");
            _exit(1);
        } else if (pid > 0) {
            int status;
            waitpid(pid, &status, 0);
            printf("Server: esecuzione completata (exit status: %d)\n", WEXITSTATUS(status));
        } else {
            perror("fork fallita, ritornato pid -1");
            return 1;
        }

    } else if (strcmp(argv[1], "-c") == 0) {
        if (argc < 4) {
            fprintf(stderr, "Uso client: %s -c <pid_server> <comando>\n", argv);
            return 1;
        }

        pid_t server_pid = (pid_t)atoi(argv[2]);
        const char *cmd_name = argv[3];

        if (strlen(cmd_name) > 8) {
            fprintf(stderr, "Errore: il nome del comando supera la lunghezza massima di %d caratteri\n", 8);
            return 1;
        }

        union sigval val;
        
        strncpy((char *)&val.sival_ptr, cmd_name, 8);

        if (sigqueue(server_pid, SIGUSR1, val) == -1) {
            perror("sigqueue");
            return 1;
        }

        printf("Client: inviato 1 singolo segnale a PID %d con il comando '%s'\n", server_pid, cmd_name);

    } else {
        fprintf(stderr, "Opzione non riconosciuta: %s (usare -s o -c)\n", argv[1]);
        return 1;
    }

    return 0;
}