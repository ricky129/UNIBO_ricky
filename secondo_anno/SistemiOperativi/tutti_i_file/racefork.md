[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

```c
/*
 * Questo programma dimostra una race condition tra processi che
 * condividono memoria tramite mmap.
 */
#include <stdio.h>
#include <pthread.h>
#include <unistd.h>
#include <sys/wait.h>
#include <sys/mman.h>

#define MAX 100000

volatile int *buffer;

/*
 * Funzione eseguita da entrambi i processi. Incrementa il buffer
 * MAX volte.
 */
void *proc(void *arg) {
	for (int i = 0; i < MAX; i++)
		*buffer += 1;
}

int main() {
	/*
	 * mmap alloca una regione di memoria condivisa tra processi.
	 */
	buffer = mmap(NULL, sizeof(int), PROT_READ|PROT_WRITE, MAP_SHARED|MAP_ANONYMOUS, -1, 0);
	if (fork()) {
		// Processo padre
		proc(NULL);
		wait(NULL);
		/*
		 * Il valore finale del buffer sarà probabilmente inferiore a
		 * 200000 a causa della race condition.
		 */
		printf("SUM = %d\n", *buffer);
	}
	else {
		// Processo figlio
		proc(NULL);
	}
}

```
