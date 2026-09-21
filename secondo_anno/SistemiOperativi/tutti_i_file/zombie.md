[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

```c
#include <stdio.h>
#include <unistd.h>
#include <sys/wait.h>

int main() {
	printf("pre %d(%d)\n", getpid(), getppid());

	if (fork()) {
		int status;
		pid_t stchild;
		/*
		 * Il padre aspetta 60 secondi perché il figlio diventi un processo zombie (il figlio termina e il padre non fa la wait).
		 * $ ps ax vedo tutti i processi attivi
		 * $ gcc -o zombie zombie.c
		 * $ ./zombie
		 * $ ps ax | grep zombie: ritorna il processo zombie avviato sopra (finché non finisce il timer e il padre chiama la wait)
		 */
		sleep(60);
		printf("parent %d\n", getpid());
		stchild = wait(&status); // status serve a sapere se il figlio è terminato correttamente
		printf("%d terminated (%d)\n", stchild, WEXITSTATUS(status));
	}
	else {
		printf("child %d (%d)\n", getpid(), getppid());
		_exit(42); // faccio uscire il figlio
	}
	printf("post %d\n", getpid());
}

```
