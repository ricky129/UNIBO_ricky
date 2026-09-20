#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include <signal.h>
#include <errno.h>
#include <sys/types.h>
#include <sys/wait.h>

static volatile sig_atomic_t server_got_req = 0;
static char global_cmd[8 + 1] = {0};
static pid_t client_pid = 0;

void server_handler(int sig, siginfo_t *info, void *context) {
    (void)sig;
    (void)context;

    memcpy(global_cmd, &info->si_value.sival_ptr, sizeof(info->si_value.sival_ptr));
    global_cmd[8] = '\0';

    client_pid = info->si_pid;
    server_got_req = 1;
}

void run_server(void) {
    printf("[SERVER] Attivo con PID: %d\n", getpid());
    fflush(stdout);

    struct sigaction sa;
    memset(&sa, 0, sizeof(sa));
    sa.sa_sigaction = server_handler;
    sa.sa_flags = SA_SIGINFO;
    sigemptyset(&sa.sa_mask);

    if (sigaction(SIGUSR1, &sa, NULL) == -1) {
        perror("sigaction server");
        exit(1);
    }

    while (!server_got_req) {
        pause();
    }

    printf("[SERVER] Comando '%s' ricevuto da Client (PID %d)\n", global_cmd, client_pid);
    fflush(stdout);

    pid_t pid = fork();
    if (pid == 0) {
        char *exec_args[] = {global_cmd, NULL};
        execvp(global_cmd, exec_args);
        
        perror("[SERVER FIGLIO] Errore execvp");
        _exit(255);
    } else if (pid > 0) {
        int status;
        waitpid(pid, &status, 0);

        union sigval reply_val;
        memset(&reply_val, 0, sizeof(reply_val));

        if (WIFEXITED(status)) {
            int exit_code = WEXITSTATUS(status);
            if (exit_code == 255) {
                reply_val.sival_int = -1:
            } else {
                reply_val.sival_int = exit_code;
            }
        } else if (WIFSIGNALED(status)) {
            reply_val.sival_int = 128 + WTERMSIG(status);
        }

        printf("[SERVER] Invio esito (%d) al Client PID %d...\n", reply_val.sival_int, client_pid);
        fflush(stdout);

        if (sigqueue(client_pid, SIGUSR2, reply_val) == -1) {
            perror("sigqueue verso client");
        }
    } else {
        perror("fork");
        exit(1);
    }
}

static volatile int client_got_reply = 0;
static volatile int reply_result = 0;

void client_handler(int sig, siginfo_t *info, void *context) {
    (void)sig;
    (void)context;

    reply_result = info->si_value.sival_int;
    client_got_reply = 1;
}

void run_client(pid_t server_pid, const char *cmd_name) {
    if (strlen(cmd_name) > 8) {
        fprintf(stderr, "[CLIENT] Errore: il nome del comando supera %d caratteri\n", 8);
        exit(1);
    }

    struct sigaction sa;
    memset(&sa, 0, sizeof(sa));
    sa.sa_sigaction = client_handler;
    sa.sa_flags = SA_SIGINFO;
    sigemptyset(&sa.sa_mask);

    if (sigaction(SIGUSR2, &sa, NULL) == -1) {
        perror("sigaction client");
        exit(1);
    }

    union sigval val;
    memset(&val, 0, sizeof(val));
    strncpy((char *)&val.sival_ptr, cmd_name, 8);

    printf("[CLIENT PID %d] Inviando il comando '%s' al Server PID %d...\n", getpid(), cmd_name, server_pid);
    fflush(stdout);

    if (sigqueue(server_pid, SIGUSR1, val) == -1) {
        perror("sigqueue verso server");
        exit(1);
    }

    printf("[CLIENT] In attesa del completamento dell'esecuzione sul server...\n");
    fflush(stdout);

    while (!client_got_reply) {
        pause();
    }

    if (reply_result == -1) {
        printf("[CLIENT] ESITO: Errore di esecuzione sul server (comando non trovato o execvp fallita)!\n");
    } else {
        printf("[CLIENT] ESITO: Il programma è terminato con valore di ritorno: %d\n", reply_result);
    }
}

int main(int argc, char *argv[]) {
    if (argc < 2) {
        fprintf(stderr, "Uso:\n  Server: %s -s\n  Client: %s -c <pid_server> <comando>\n", argv, argv);
        return 1;
    }

    if (strcmp(argv[1], "-s") == 0) {
        run_server();
    } else if (strcmp(argv[1], "-c") == 0) {
        if (argc < 4) {
            fprintf(stderr, "Uso client: %s -c <pid_server> <comando>\n", argv);
            return 1;
        }
        pid_t server_pid = (pid_t)atoi(argv[2]);
        run_client(server_pid, argv[3]);
    } else {
        fprintf(stderr, "Opzione non valida: %s\n", argv[1]);
        return 1;
    }

    return 0;
}