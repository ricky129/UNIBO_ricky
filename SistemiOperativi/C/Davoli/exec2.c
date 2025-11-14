#include <stdio.h>
#include <unistd.h>

int main() {
	char *exec_argv[] = {
		"env", NULL
	};
	char *env_argv[] = {
		"USER=renzox", "prova=sistemi operativi", NULL
	};
	printf("pre %d\n", getpid());

	execve("/usr/bin/env", exec_argv, env_argv);
	printf("post %d\n", getpid());
}
