[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

```c
#include <stdio.h>
#include <unistd.h>

int main() {
	printf("pre %d(%d)\n", getpid(), getppid());
	if (fork())
		printf("parent %d\n", getpid());
	else
		printf("child %d (%d)\n", getpid(), getppid());
	printf("post %d\n", getpid());
}

```
