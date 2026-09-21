[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

```c
/*
 * Questo programma cambia la directory di lavoro corrente del processo.
 * Prende come argomento il percorso della nuova directory.
 */
#include <stdio.h>
#include <unistd.h>
#include <errno.h>
#include <stdlib.h>
#include <linux/limits.h>

int main(int argc, char *argv[]) {
	char path[PATH_MAX]; 
	if (getcwd(path, PATH_MAX) == NULL)
		exit(1);
	printf("cwd %s\n",path);
	/*
	 * chdir() cambia la directory di lavoro corrente.
	 * Ritorna 0 in caso di successo, -1 in caso di errore.
	 */
	int err = chdir(argv[1]);
	if (err == -1)
		perror("chdir");
	if (getcwd(path, PATH_MAX) == NULL)
		exit(1);
	printf("cwd %s\n",path);
}
```
