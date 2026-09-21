[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

```c
#include <stdio.h>

// ho più controllo sui bit che uso, posso shiftarli liberamente invece che
// gestire direttamente le variabili
typedef enum {
  READ = 1 << 0,  // 0001
  WRITE = 1 << 1, // 0010
  EXEC = 1 << 2   // 0100
} Permission;

void print_bits(int n) {
  for (int i = sizeof(n) * 8 - 1; i >= 0; i--)
    printf("%d", (n >> i) & 1);
}

int main() {
  Permission p = READ | WRITE; // voglio stampare 0011
  print_bits(p);
  p |= EXEC;
  print_bits(p);
  p = p & ~WRITE;
  print_bits(p);
  return 0;
}

```
