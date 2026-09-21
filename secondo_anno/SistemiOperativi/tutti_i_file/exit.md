[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

```c
#include <stdio.h>
#include <unistd.h>

int main() {
	/*
	 * Il valore di ritorno di questo codice viene salvato in ?: echo $?. Il valore di ritorno dei programmi
	 * è utile per lo shell scripting: il valore di ritorno viene usato come condizione da analizzare negli if.
	 * $ cmp exit.c exit.c
	 * $ echo $?
	 * $ output: 1
	 */
	_exit(42);
}

```
