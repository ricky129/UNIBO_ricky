[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

```c
#include <stdio.h>
#include <unistd.h>

int main() {
	 // exec_argv[0] di solito è il nome del programma che lanciamo
	char *exec_argv[] = {
		"ls", "-l", "/", NULL // NULL per dire che abbiamo finito
	};
	printf("pre %d\n", getpid());

	// NULL come parametro vuol dire che non abbiamo nessun enviornment */
	execve("/usr/bin/ls", exec_argv, NULL);
	 // Questo statement, se exec ha successo, non verrà mai eseguito. exec sostituisce il codice in esecuzione con il codice caricato.
	printf("post %d\n", getpid());
}

```
