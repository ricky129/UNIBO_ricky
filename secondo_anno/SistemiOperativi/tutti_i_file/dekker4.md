[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

```c
/*
 * Questo programma è un'altra versione dell'algoritmo di Dekker.
 */
#include <stdio.h>
#include <pthread.h>

#define MAX 100000

volatile int buffer;

volatile int p1_wants_to_enter;
volatile int p2_wants_to_enter;

volatile int favored;

void *p1(void *arg) {
	for (int i = 0; i < MAX; i++) {
		p1_wants_to_enter = 1;
		while (p2_wants_to_enter) {
			if (favored == 2) {
				p1_wants_to_enter = 0;
				while (favored == 2);
				p1_wants_to_enter = 1;
			}
		}
		buffer++;
		favored = 2;
		p1_wants_to_enter = 0;
	}
}

void *p2(void *arg) {
	for (int i = 0; i < MAX; i++) {
		p2_wants_to_enter = 1;
		while (p1_wants_to_enter) {
			if (favored == 1) {
				p2_wants_to_enter = 0;
				while (favored == 1);
				p2_wants_to_enter = 1;
			}
		}
		buffer++;
		favored = 1;
		p2_wants_to_enter = 0;
	}
}

int main() {
	pthread_t pp1, pp2;
	favored = 1;
	pthread_create(&pp1, NULL, p1, NULL);
	pthread_create(&pp2, NULL, p2, NULL);
	pthread_join(pp1, NULL);
	pthread_join(pp2, NULL);
	printf("SUM = %d\n", buffer);
}

```
