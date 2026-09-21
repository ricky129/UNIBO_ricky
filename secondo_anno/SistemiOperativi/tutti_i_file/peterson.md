[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

```c
/*
 * Questo programma implementa l'algoritmo di Peterson per la mutua
 * esclusione tra due thread.
 */
#include <stdio.h>
#include <pthread.h>

#define MAX 100000

volatile int buffer;

volatile int p1_wants_to_enter;
volatile int p2_wants_to_enter;

volatile int favored;

/*
 * Funzione eseguita dal thread 1.
 */
void *p1(void *arg) {
	for (int i = 0; i < MAX; i++) {
		p1_wants_to_enter = 1;
		favored = 2;
		while (p2_wants_to_enter && favored == 2);
		// Sezione critica
		buffer++;
		p1_wants_to_enter = 0;
	}
}

/*
 * Funzione eseguita dal thread 2.
 */
void *p2(void *arg) {
	for (int i = 0; i < MAX; i++) {
		p2_wants_to_enter = 1;
		favored = 1;
		while (p1_wants_to_enter && favored == 1);
		// Sezione critica
		buffer++;
		p2_wants_to_enter = 0;
	}
}

int main() {
	pthread_t pp1, pp2;
	pthread_create(&pp1, NULL, p1, NULL);
	pthread_create(&pp2, NULL, p2, NULL);
	pthread_join(pp1, NULL);
	pthread_join(pp2, NULL);
	printf("SUM = %d\n", buffer);
}

```
