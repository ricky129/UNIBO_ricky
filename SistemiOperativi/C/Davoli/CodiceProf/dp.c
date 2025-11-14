#include <stdio.h>
#include <unistd.h>
#include <sys/wait.h>

int main() {
	printf("pre %d(%d)\n", getpid(), getppid());

	if (fork()) {
		int status;
		pid_t stchild;
		printf("parent %d\n", getpid());
		sleep(1);
		_exit(84);
	}
	else {
		printf("child %d (%d)\n", getpid(), getppid());
		sleep(2);
		printf("child %d (%d)\n", getpid(), getppid());
		_exit(42);
	}
}
