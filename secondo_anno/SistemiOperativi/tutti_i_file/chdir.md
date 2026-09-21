[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

```c
#include <stdio.h>
#include <unistd.h>
#include <errno.h>
#include <stdlib.h>
#include <linux/limits.h> // Contiene la costante PATH_MAX

int main(int argc, char *argv[]) {
	/*
	 * Questo programma cambia la directory di lavoro corrente del processo.
	 * Prende come argomento il percorso della nuova directory.
	 */

	char path[PATH_MAX]; // Buffer per memorizzare il percorso della directory corrente

	/*
	 * getcwd() scrive il percorso della directory di lavoro corrente
	 * nel buffer 'path'. PATH_MAX è la lunghezza massima di un percorso.
	 * Se getcwd() fallisce, ritorna NULL.
	 */
	if (getcwd(path, PATH_MAX) == NULL)
		exit(1); // Esce in caso di errore
	printf("cwd prima: %s\n",path);

	/*
	 * chdir() cambia la directory di lavoro corrente.
	 * Ritorna 0 in caso di successo, -1 in caso di errore.
	 * argv[1] è il primo argomento passato al programma (la nuova directory).
	 */
	int err = chdir(argv[1]);
	if (err == -1)
		perror("chdir"); // Stampa un messaggio di errore se chdir() fallisce

	/*
	 * Stampa la nuova directory di lavoro corrente per verificare il cambiamento.
	 */
	if (getcwd(path, PATH_MAX) == NULL)
		exit(1);
	printf("cwd dopo: %s\n",path);
}

```
