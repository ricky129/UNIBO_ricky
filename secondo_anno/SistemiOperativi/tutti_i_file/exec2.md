[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

```c
/*
 * Questo programma esegue il comando "env" con un ambiente
 * personalizzato.
 */
#include <stdio.h>
#include <unistd.h>

int main() {
	char *exec_argv[] = {
		"env", NULL
	};
	char *env_argv[] = {
		"USER=renzox", "prova=sistemi operativi", NULL
	};
	printf("pre %d\n", getpid());

	/*
	 * execve sostituisce il processo corrente con una nuova immagine
	 * di processo. Il primo argomento è il percorso del programma da
	 * eseguire, il secondo è un array di stringhe che rappresentano
	 * gli argomenti del programma, e il terzo è un array di
	 * stringhe che rappresentano l'ambiente del nuovo programma.
	 */
	execve("/usr/bin/env", exec_argv, env_argv);
	// Se execve ha successo, questa riga non viene mai eseguita.
	printf("post %d\n", getpid());
}

```
