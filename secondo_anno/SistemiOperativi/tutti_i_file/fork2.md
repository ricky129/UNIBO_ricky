[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

```c
#include <stdio.h>
#include <unistd.h>
#include <sys/wait.h>

int main() {
	/*
	 * pre stamperà il pid del padre, 'post' viene stampato due volte, una con l'id del padre e una del figlio.
	 */
	printf("pre %d(%d)\n", getpid(), getppid());

	if (fork()) {
		int status;
		pid_t stchild;
		printf("parent %d\n", getpid());
		/*
		 * La shell ha aspettato che finisse il processo figlio per continuare. la shell è tornata attivo ma il processo
		 * figlio continua a runnare. se vogliamo che il padre aspetti il processo figlio dobbiamo usare un'altra systemcall
		 * chiamata wait()
		 */
		stchild = wait(&status); // status serve a sapere se il figlio è terminato correttamente
		printf("%d terminated (%d)\n", stchild, WEXITSTATUS(status));
	}
	else {
		sleep(2);
		printf("child %d (%d)\n", getpid(), getppid());
		_exit(42); // faccio uscire il figlio
	}
	printf("post %d\n", getpid());
}

```
