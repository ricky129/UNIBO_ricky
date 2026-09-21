[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

```c
/*
 * Questo programma implementa l'algoritmo di Peterson per la mutua
 * esclusione tra N thread.
 */
#include <stdio.h>
#include <pthread.h>
#include <stdlib.h>

#define MAX 100000
#define N 4

volatile int buffer;

volatile int wants_to_enter[N];
volatile int favored[N];

/*
 * Funzione di lock per l'algoritmo di Peterson generalizzato.
 */
void lock(int p) {
	int i;
	for (i = 1; i < N; i <<= 1) {
		wants_to_enter[p] = i;
		favored[i] = p;
		for (int j = 0; j < N; j++) {
			if (p != j) {
				while(wants_to_enter[j] >= i && favored[i] == p);
			}
		}
	}
}

/*
 * Funzione di unlock per l'algoritmo di Peterson generalizzato.
 */
void unlock(int p) {
	wants_to_enter[p] = 0;
}

/*
 * Funzione eseguita da ciascun thread.
 */
void *proc(void *arg) {
	int p = * (int *) arg;
	for (int i = 0; i < MAX; i++) {
		lock(p);
		// Sezione critica
		buffer++;
		unlock(p);
	}
}

int main() {
	pthread_t pp[N];
	int id[N];
	for (int i = 0; i < N; i++) {
		id[i] = i;
		pthread_create(&pp[i], NULL, proc, &id[i]);
	}
	for (int i = 0; i < N; i++)
		pthread_join(pp[i], NULL);
	printf("SUM = %d\n", buffer);
}


```
