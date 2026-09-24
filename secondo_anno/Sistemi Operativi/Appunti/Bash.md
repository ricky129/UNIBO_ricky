[[UNIBO_ricky/secondo_anno/Sistemi Operativi/Appunti/Sistemi operativi|← Sistemi Operativi]]

Date: November 13, 2025
Prof: Sciullo
Created by: Riccardo Marchesini
Last updated time: November 13, 2025 1:34 PM

## Pragma

#pragma pack permette di definire la dimensione usata per ogni tipo di dato, cambiando la dimensione del padding. permette di scambiare tempo della cpu con uso della ram.

# Le system calls

Gcc invoca una toolchain per compilare un programma:
# preprocessore - compilatore - ottimizzatore - assemblatore - linker .

- gcc -v -o hello_world hello_world.c permette di vedere i passaggi;
- gcc -E ... esegue solo il preprocessore e manda l’output in stdout;
- gcc -S hello_world.c si ferma dopo il compilatore e l’ottimizzatore, quindi produce assembler.ì;
- gcc hello_world.s genera l’eseguibile a partire dal sorgente assembler;
- gcc hello_world.o chiama solo il linker.

### Proviamo a fare a meno di stdout.h

```c
int main () {
	return 42;
}
```

```c
int main () {
	int i;
	for (i = 0; i < 10000000; i++);
	return 42;
}
```

```bash
gcc -o 42 42.c
./42
gcc -S 42.c
cat 42.s # si vede nell'assembler il loop di attesa
ls
gcc -02 -o 42 42.c # chiediamo all'ottimizzatore di eliminare il codice inutile.
./42
gcc -02 -S 42.c
cat 42.c # infatti nell'assembler è sparito il loop
```

```c
int main () {
	volatile int i;
	for (i = 0; i < 10000000; i++);
	return 42;
}
```

1.  gcc -static 42.c compiliamo il programma in modo statico, ovvero senza libreria dinamiche: quando usi l'opzione -static con gcc, stai istruendo il compilatore (e, più precisamente, il **linker**) ad effettuare un **collegamento statico** del tuo programma, che nel tuo esempio è 42.c. Questo significa che tutte le **librerie** di cui il tuo programma ha bisogno, come la standard C library (libc), **vengono incorporate direttamente** nel file eseguibile finale;
2. nm a.out mostra che viene incluso il codice per un sacco di metodi non usati, come printf e scanf.

---

## _start

1.  gcc -c 42.c compila e assembla ma non esegue il linker: il codice viene convertito in binario ma non vengono inclusi i metodi necessari per la sua esecuzione. Questo è utile per progetti grandi, dove più file oggetto vengono uniti in un unico eseguibile, effettuando il linker una sola volta;
2. ld 42.o eseguiamo il linker direttamente sul file oggetto, ma dentro di esso non ci sono le librerie necessarie per il link, quindi restituisce l’errore: “manca _start”.

Il punto di ingresso di un programma in Unix è il simbolo _start, che a sua volta chiama il main, ed è anche il punto dove il codice ritorna dopo essere uscito dal main. In questo caso, lo start chiama la syscall exit per terminare il processo. Si può vedere questa cosa leggendo il codice assembly di un file di codice c.

```nasm
.text
  
.globl _start

_start: # _start is the entry point known to the linker
        xor %ebp, %ebp            # effectively RBP := 0, mark the end of stack frames
        mov (%rsp), %edi          # get argc from the stack (implicitly zero-extended to 64-bit)
        lea 8(%rsp), %rsi         # take the address of argv from the stack
        lea 16(%rsp,%rdi,8), %rdx # take the address of envp from the stack
        xor %eax, %eax            # per ABI and compatibility with icc
        call main                 # %edi, %rsi, %rdx are the three args (of which first two are C standard) to main

        xor  %rdi, %rdi   # clean rdi
        mov  %eax, %edi   # copy eax to edi (syscall first arg)
        mov  $60, %eax    # exit
        syscall
```

1.  rm a.out
2. as -o crt0r.o crt0r.S Il codice assembly contenuto in crt0r.S viene tradotto direttamente in codice macchina binario e salvato nel file oggetto chiamato crt0r.o;
3. ld -o a.out crt0r.o 42.o Viene creato un file eseguibile binario chiamato **a.out**. Questo file ora ha un punto di ingresso valido (_start) e il codice del tuo programma;
4. ./a.out 
5. echo $? risultato del programma c (lunghezza di int 42);
- nm crt0r.o output:
    - T _start Questo file *definisce* (T) il punto di ingresso _start. Questo soddisfa il requisito del sistema operativo;
    - U main Il codice in _start (scritto in assembly) ad un certo punto fa una chiamata a main (call main). Poiché main non è scritto in crt0r.S, per questo file oggetto è un simbolo *indefinito* (U).

crt0r.o definisce _start ma ha necessita' (U-ndefined) main .

- avr-gcc cross compiler che permette di compilare un programma in un’architettura diversa dalla propria.

---

## Da C a Assembly

```c
long mystrlen(char *s) {   // lunghezza di una stringa
        long len;
        for (len = 0; *s != 0; len++)
                s++;
        return len;
}

long mywrite(char *s) { //stampa una stringa
        long addr = (long) s; //addr e' l'indirizzo della stringa
        long len = mystrlen(s); // e len e' la lunghezza
        register long r_syscallno asm("rax") = 1; // mette nel registro rax il numero della syscall 1=write
                                                  // l'elenco completo in /usr/include/x86_64-linux-gnu/asm/unistd_64.h
                                                  // mutatis mutandis se usare un'altra architetttura di processore
        register long r_arg1 asm("rdi") = 1;      // da "man 2 write" si vede che il 1' paramentro e' il fd. 1 e' stdout
        register long r_arg2 asm("rsi") = addr;   // secondo parametro l'indirizzo del buffer da mettere in output
        register long r_arg3 asm("rdx") = len;    // terzo parametro e' la lunghezza
        register long r_retvalue asm("rax");      // chiamo r_retvalue il registro rax, dove le syscall mettono il valore di rit.
        asm("syscall");                           // genera la trap per "svegliare" il kernel
        return r_retvalue;                        // restituisco il valore di ritorno
}

void myexit(long value) {                   // termina il chiamante
        register long r_syscallno asm("rax") = 60;  // la ssytem call 60 e' _exit
        register long r_arg1 asm("rdi") = value;   // ed ha un solo parametro: il valore di ritorno
        asm("syscall");
}

void _start(void) {
        long retvalue;
        retvalue = mywrite("hello world\n"); // stampa la famosa stringa
        myexit(retvalue);                    // e resituisci come exit status il valore di ritorno della write
                                             // e' il numero dei caratteri stampati (o il codice di erroe in negativo).
}Questo programma stampa la stringa "hello world\n" sul terminale e poi termina, restituendo un codice di uscita pari al numero di caratteri che ha stampato (12). Lo fa senza linkare alcuna libreria standard, ma parlando direttamente con il kernel Linux tramite istruzioni assembly inline.
```

```c
typedef unsigned char uint8_t;
#define DDRC (*(volatile uint8_t *) 0x27)
#define PORTC (*(volatile uint8_t *) 0x28)

int main(void)
{
        volatile int i;
        DDRC |= 1 << 5;
        for (;;) {
                for (i=0; i < 32767; i++)
                        ;
                PORTC ^= 1 << 5;
        }
}
```

Questo codice ha permesso al prof, dopo averlo tradotto col cross compiler, di controllare un led di un piccolo circuito integrato collegato al laptop.