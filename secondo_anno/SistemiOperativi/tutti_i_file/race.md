[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

```c
/*
 * Questo programma dimostra una race condition. Due thread
 * incrementano una variabile condivisa senza alcun meccanismo di
 * sincronizzazione.
 */
#include <stdio.h>
#include <pthread.h>

#define MAX 100000

//_Atomic volatile int buffer = 0;
volatile int buffer = 0;

/*
 * Funzione eseguita da entrambi i thread. Incrementa il buffer
 * MAX volte.
 */
void *proc(void *arg) {
	for (int i = 0; i < MAX; i++)
		buffer += 1;
}

int main() {
	pthread_t p1, p2;
	// Creazione di due thread che eseguono la funzione proc
	pthread_create(&p1, NULL, proc, NULL);
	pthread_create(&p2, NULL, proc, NULL);
	// Attesa della terminazione dei thread
	pthread_join(p1, NULL);
	pthread_join(p2, NULL);
	/*
	 * Il valore finale del buffer sarà probabilmente inferiore a
	 * 200000 a causa della race condition.
	 */
	printf("SUM = %d\n", buffer);
}

```
