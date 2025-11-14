#include<stdio.h>

typedef enum {
	READ = 1 << 0, // 0001
	WRITE = 1 << 1, // 0010
	EXEC = 1 << 2, // 0100 
} Permission;

void print_bits(int number) {
	for (int i = 7; i > -1; i--) {
		printf("%d", (number >> i) & 1);
	}
	printf("\n");
}

int main() {
	Permission p = READ | WRITE;
	p = p & ~EXEC;
	print_bits(p);
	p |= EXEC;
	print_bits(p);
	p = p & ~WRITE;
	print_bits(p);
	return 0;
}

