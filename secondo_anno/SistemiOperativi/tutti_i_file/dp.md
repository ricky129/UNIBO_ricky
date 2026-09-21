[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

```c
#include <stdio.h>
#include <unistd.h>
#include <sys/wait.h>

/*
 * Questo programma dimostra il concetto di un processo
 * "detached" (o orfano). Un processo "detached" è un
 * processo il cui genitore è terminato.
 */
int main() {
	printf("pre %d figlio di (%d)\n", getpid(), getppid());

	if (fork()) {
		// Processo genitore
		printf("parent %d figlio di (%d)\n", getpid(), getppid());
		/**
		 * Il genitore dorme per 1 secondo e poi termina, mentre
		 * il figlio è ancora in esecuzione.
		 */
		sleep(1);
		_exit(84);
	}
	else {
		// Processo figlio
		printf("child %d figlio di (%d)\n", getpid(), getppid());
		/**
		 * Il figlio dorme per 2 secondi. Nel frattempo,
		 * il genitore terminerà.
		 */
		sleep(2);
		/*
		 * Quando il processo genitore muore, il processo figlio
			* diventa orfano e viene adottato dal processo 'init'
			* (PID 1). Questo può essere osservato controllando di
			* nuovo il PID del genitore.
		 */
		printf("child %d figlio di (%d)\n", getpid(), getppid());
		_exit(42);
	}
}

```
