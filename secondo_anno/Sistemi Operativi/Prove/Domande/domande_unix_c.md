Qual è la funzione di un compilatore?
Qual è la funzione di un interprete?
Cosa è un linguaggio assemblativo (assembly)? 

Come nasce il sistema operativo UNIX?
Perché nasce il linguaggio C?
Quali sono i principi fondamentali del linguaggio C?
In che linguaggio è scritto il Compilatore C? Perché?
Cosa è un cross-compiler?

Cosa significa oggi UNIX? Linux è UNIX?

RAPPRESENTAZIONE DEI DATI
Come vengono rappresentati in memoria gli interi con e senza segno?
Big endian/little endian, cosa sono?
A cosa servono i numeri ottali o esadecimali?
Le operazioni & (and), | (or), ~ (not): come funzionano?
Cosa fa l'operazione ^ (xor)?
Come si fa ad "accendere" bit?
Come si fa a "spegnere" bit?
dati A e B come si fa a controllare se alcuni bit di A sono accesi in B?
dati A e B come si fa a controllare se tutti i bit di A sono accesi in B?
come si fa a considerare solo alcuni bit di un intero (mascheramento)?
some si può usare il mascheramento per fare l'operazione modulo di una potenza di 2?

BASH base
Qual è la sintassi tipica dei comandi UNIX?
Cosa è un file system?
UNIX usa il file system come strumento di naming. Cosa significa?
Cosa sono la home directory e la current working directory?
Qual è la struttura tipica del file system di UNIX?
Cosa sono i Pathname assoluti e relativi
Cosa fanno i comandi ls, echo, date, cat, more, less?
Cosa fanno i comandi touch, cp, mkdir, rmdir, rm, rmdir?
A cosa serve il comando man? Quali sono le sezioni di man?
Cosa fanno i comandi file, whoami, groups
Quale è il significato dei singoli elementi delle righe ottenute con "ls -l"?
Come si cambiano i permessi di un file o una directory?
Link fisici e simbolici: cosa sono e quali sono i comandi per crearli?
Simboli speciali nella scrittura dei pathname (wildcards): quali sono e cosa significano?
Esecuzione in foregound e background, cosa significa?
I file standard: stdin, stdout, stderr. Cosa sono? Come si usano?
Cosa è e a cosa serve la ridirezione?
Cosa è e a cosa serve la pipe?
Cosa fanno i comandi find, grep?

Linguaggio C: concetti base
Il comando gcc: cosa fa? quali sono i passi gestiti da gcc?
Cosa sono i file con suffisso ".c"? e i file .h?
Come si selezionano solo alcuni dei passi di gcc?
A cosa serve "volatile" nella definizione di una variabile?
Cosa è in grado di fare il linguaggio C senza la libreria standard?
In realtà in linux l'esecuzione del programma inizia dalla funzione _start, non main: perché?
Come fa un programma C a eseguire una system call?
Come fa un programma C senza libreria standard a eseguire una system call?
Come si fa in C a leggere o scrivere dati a un indirizzo costante della memoria (o del bus)?
Come si è evoluto il linguaggio C nel tempo e quali sono gli standard?
Come si costruisce il programma eseguibile per un programma costituito da molteplici file sorgenti?
Cosa sono le librerie?
Cosa significa linking statico e linkin dinamico?

Linguaggio C:
caratteri ammessi, commenti, spazi, indentazione
identificatori leciti
definizione di variabili
operatori aritmetici? qual è la loro funzione?
interi con e senza segno
interi di varia ampiezza
overflow
operatore modulo
operatori di confronto
operatori di shift (con e senza segno)
operatori bit a bit
operatori di assegnamento
operatori di assegnamento-modifica
L-valori/R-valori
operatori di pre/post incremento/decremento

espressioni di controllo dell'esecuzione (quelle negli if/while ...)
operatori logici (&& || ...) cortocircuitazione

espressione condizionale ?:

istruzioni e blocchi {}
quale è la sintassi e il significato delle istruzioni:
* if, while, do...while, for
* switch
* break/continue

tipi base:
* integer: char, short, int, long, long long
* signed/unsigned
* significato di char
* conversione fra tipi interi
* floating point: float, double, long double
* conversione fra tipi floating point
* conversione fra int/floating point
* nuovi tipi bool/_Complex
* il tipo void

costanti numeriche intere e floating point
Costanti carattere
Costanti stringa

l'operatore sizeof

Puntatori
operatori & e *
il puntatore NULL
significato e uso di void *
aritmetica dei puntatori
incremento/decremento di puntatori
conversione puntatori/interi
come stampare puntatori

strutture/unioni, operatore . (punto)
puntatori a strutture, operatore ->
campi di bit nelle strutture
assegnamento di strutture/unioni
costruttori di strutture
campi senza nome in strutture/unioni.
tipi incompleti di struttura/unione

Array, operatore []
definizione di array
array e puntatori
inizializzazione di array
stringhe per inizializzare array
array multidimenzionali
array di puntatori

enum
typedef

goto e label

funzioni: dichiarazione e definizione
passaggio per valore
return
funzioni static
puntatori a funzione
array di dimensione variabile: come parametro, come variabili locali

variabili locali e globali
variabili static
variabili extern
variabili volatile
variabili register
const

operatore cast (conversione esplicita di tipo)
conversione automatica di tipo nelle espressioni
conversione automatica di tipo negli assegnamenti
conversione automatica di tipo nei parametri delle funzioni

preprocessore: costanti, macro, compilazione condizionale
macro di più linee
do while(0) - (statement expression/estensione gcc)
#if 0
Macro a numero variabile di parametri.
#undef
#error #warning

C approfondimenti
char, signed char, unsigned char
uso di !!
operatore virgola
unioni
allineamento
operatore offsetof
array flessibile come (ultimo) campo di struttura
for con parti omesse.
switch: range di valori, default, 
inizializzazione vettori (con indici e range)
inizializzazione strutture e unioni
typeof (estensione gcc e C23) __auto_type (estensione gcc)
funzioni a numero variabile di parametri (variadiche)
funzioni nidificate (estensione gcc)
funzioni inline
preprocessore: stringification/concatenazione
macro variadiche
macro predefinite

librerie approfondimenti:
stdio: operazioni su FILE (*printf *scanf ...)
il parametro di formato di *printf/*scanf
funzioni su stringhe
stdint
heap memory allocation
getopt/getopt_long

UNIX approfondimenti:
cosa è e come si usa history (estensione ! e ctrl-R)
pid ppid
job control
foregroung background
ps top
nice
find & locate
du & df
ln - link fisico e simbolico
rm
script e sharp-bang
variabili shell e variabili di ambiente (environment)
command substitution
sequenze
sequenze condizionali
subshell()
here is document <<
expr
exit status
if/then/elif/fi
test [] [[]]
case..in/esac
while..do/done
for..in/do/done
read
let (bash only)
source (or dot)
pushd/popd
head/tail/cut
sort/uniq
wc/tr
tar
touch
sed/awk
funzioni shell