[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

# Note sulla programmazione in C: Gestione dei processi

Questo documento spiega i concetti di gestione dei processi in C, basandosi sugli esempi di codice forniti.

## 1. Creazione di processi con `fork()`

La chiamata di sistema `fork()` crea un nuovo processo, che è una copia esatta del processo chiamante. Il nuovo processo è chiamato "figlio" e il processo originale è il "genitore".

La chiamata `fork()` restituisce:
*   Un valore diverso da zero (il PID del figlio) al processo genitore.
*   `0` al processo figlio.
*   `-1` se si è verificato un errore.

Questo permette di scrivere codice che viene eseguito in modo diverso nel processo genitore e in quello figlio.

### Esempio: `fork.c`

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
*Il programma stampa true e poi false perché il processo padre crea un processo figlio. Il figlio riparte dall'inizio. Il valore di fork() per il processo genitore è il valore identificativo del processo figlio, che è !=0, per il figlio viene restituito il valore zero.*

## 2. ID di processo: `getpid()` e `getppid()`

*   `getpid()`: restituisce l'ID di processo (PID) del processo chiamante.
*   `getppid()`: restituisce il PID del genitore del processo chiamante.

Questi sono utili per identificare e gestire i processi.

## 3. Esecuzione di nuovi programmi con `execve()`

La chiamata di sistema `execve()` sostituisce l'immagine del processo corrente con una nuova. Questo è il modo in cui viene eseguito un nuovo programma. Se `execve()` ha successo, il codice del programma originale dopo la chiamata non viene mai eseguito.

### Esempio: `exec0.c`

Questo esempio esegue il comando `ls -l /`.

```c
#include <stdio.h>
#include <unistd.h>

int main() {
	/*
	 * exec_argv[0] di solito è il nome del programma che lanciamo
	 */
	char *exec_argv[] = {
		"ls", "-l", "/", NULL // NULL per dire che abbiamo finito
	};
	printf("pre %d\n", getpid());

	/* NULL come parametro vuol dire che non abbiamo nessun enviornment */
	execve("/usr/bin/ls", exec_argv, NULL);
	/*
	 * Questo statement, se exec ha successo, non verrà mai eseguito. exec sostituisce il codice in esecuzione con il codice caricato.
	 *
	 */
	printf("post %d\n", getpid());
}
```

### Esempio: `exec1.c` e `exec2.c`

Questi esempi mostrano come passare le variabili d'ambiente al nuovo programma.

```c
// exec1.c
execve("/bin/bash", exec_argv, env_argv);

// exec2.c
execve("/usr/bin/env", exec_argv, env_argv);
```
*Quando ha passato l'environment ha creato una shell e la shell ha riempito tutti i campi*

## 4. Attesa di processi figli con `wait()`

Un processo genitore può attendere la terminazione di un processo figlio usando la chiamata di sistema `wait()`. Questo è importante per evitare processi zombie e per ottenere lo stato di uscita del figlio.

### Esempio: `fork2.c`

```c
#include <stdio.h>
#include <unistd.h>
#include <sys/wait.h>

int main() {
	printf("pre %d(%d)\n", getpid(), getppid());

	if (fork()) {
		int status;
		pid_t stchild;
		printf("parent %d\n", getpid());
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
*La shell ha aspettato che finisse il processo figlio per continuare. la shell è tornata attivo ma il processo figlio continua a runnare. se vogliamo che il padre aspetti il processo figlio dobbiamo usare un'altra systemcall chiamata wait()*

La macro `WEXITSTATUS()` è usata per ottenere lo stato di uscita del processo figlio dalla variabile `status`.

## 5. Terminazione di un processo con `_exit()`

La chiamata di sistema `_exit()` termina un processo immediatamente. Accetta un argomento intero che è lo stato di uscita del processo.

### Esempio: `exit.c`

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

## 6. Processi Zombie

Un processo zombie è un processo che ha completato l'esecuzione ma ha ancora una voce nella tabella dei processi. Questo accade quando il processo genitore non ha ancora chiamato `wait()` per leggere lo stato di uscita del figlio.

### Esempio: `zombie.c`

In questo esempio, il processo genitore dorme per 60 secondi prima di chiamare `wait()`. Durante questo tempo, il processo figlio è uno zombie.

```c
#include <stdio.h>
#include <unistd.h>
#include <sys/wait.h>

int main() {
	printf("pre %d(%d)\n", getpid(), getppid());

	if (fork()) {
		int status;
		pid_t stchild;
		/*
		 * Il padre aspetta 60 secondi perché il figlio diventi un processo zombie (il figlio termina e il padre non fa la wait).
		 * $ ps ax vedo tutti i processi attivi
		 * $ gcc -o zombie zombie.c
		 * $ ./zombie
		 * $ ps ax | grep zombie: ritorna il processo zombie avviato sopra (finché non finisce il timer e il padre chiama la wait)
		 */
		sleep(60);
		printf("parent %d\n", getpid());
		stchild = wait(&status);
		printf("%d terminated (%d)\n", stchild, WEXITSTATUS(status));
	}
	else {
		printf("child %d (%d)\n", getpid(), getppid());
		_exit(42);
	}
	printf("post %d\n", getpid());
}
```

## 7. Processi "detached" (Processi orfani)

Un processo orfano è un processo il cui genitore è terminato. Nella maggior parte dei sistemi operativi, i processi orfani vengono immediatamente adottati dal processo `init` (ID di processo 1).

### Esempio: `dp.c`

In questo esempio, il processo genitore termina dopo 1 secondo, mentre il figlio dorme per 2 secondi. Questo rende il figlio un processo orfano.

```c
#include <stdio.h>
#include <unistd.h>
#include <sys/wait.h>

/*
 * Questo programma dimostra il concetto di un processo "detached" (o orfano).
 * Un processo "detached" è un processo il cui genitore è terminato.
 */
int main() {
	printf("pre %d(%d)\n", getpid(), getppid());

	if (fork()) {
		// Processo genitore
		printf("parent %d\n", getpid());
		// Il genitore dorme per 1 secondo e poi termina, mentre il figlio è ancora in esecuzione.
		sleep(1);
		_exit(84);
	}
	else {
		// Processo figlio
		printf("child %d (%d)\n", getpid(), getppid());
		// Il figlio dorme per 2 secondi. Nel frattempo, il genitore terminerà.
		sleep(2);
		/*
		 * Quando il processo genitore muore, il processo figlio diventa orfano e viene adottato dal processo 'init' (PID 1).
		 * Questo può essere osservato controllando di nuovo il PID del genitore.
		 */
		printf("child %d (%d)\n", getpid(), getppid());
		_exit(42);
	}
}
```

## 8. Costruire una Mini Shell (`minish`)

Combinando `fork()`, `execve()` e `wait()`, è possibile creare una semplice shell.

### Esempio: `minish.c`

Questo programma legge un comando dall'utente, crea un processo figlio per eseguirlo e attende il completamento del figlio.

```c
#include <stdio.h>
#include <unistd.h>
#include <sys/wait.h>

int main() {
	char cmd[1024];
	for (;;) {
		if (scanf("%s", cmd) == EOF)
			break;
		if (fork()) {
			int status;
			pid_t stchild;
			stchild = wait(&status);
			printf("%d terminated (%d)\n", stchild, WEXITSTATUS(status));
		}
		else {
			char *exec_argv[] = {
				cmd, NULL
			};
			execve(cmd, exec_argv, NULL);
			_exit(-1);
		}
	}
}
```