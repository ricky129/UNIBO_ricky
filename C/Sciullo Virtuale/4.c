#include<stdio.h>
#include<stdlib.h>
#include<time.h>

int main() {
	int n, m;
	int **A = NULL;
	srand(time(NULL));
	printf("Inserisci n m: ");
	if (scanf("%d %d", &n, &m) != 2 || n <= 0 || m <= 0 ) {
		printf("Errore nella scanf\n");
		return 1;
	}
	printf("valori inseriti %d %d\n", n, m);
	A = malloc(n * sizeof(*A)); 
	if (!A) {
		perror("malloc A");
		return 1;
	}
	for (int i = 0; i < n; i++) {
		A[i] = malloc(m * sizeof(int));
		if (!A[i]) {
			perror("malloc A[i]");
			for (int k = 0; k < i; k++) {
				free(A[k]);
			}
			free(A);
			return 1;
		}
	}
	for (int i = 0; i < n; i++) {
		for (int j = 0; j < m; j++) {
			A[i][j] = rand() % 100; // 0..99
			printf("%d\t", A[i][j]);
		}
		printf("\n");
	}
	for (int k = 0; k < n; k++) {
		free(A[k]);
	}
	free(A);
	return 0;
}

