# Linguaggi imperativi e dichiarativi

## Imperativi

Basati sulla nozione di stato: locazioni di memoria contenti dei valori, es. le istruzioni. Le funzioni sono fisse e vengono chiamate direttamente. es. C e Pascal

## Dichiarativi

Basati sulla nozione di funzione o di relazione: le istruzioni sono dichiarazioni di nuovi valori, in modo diretto, dichiarando come dev’essere fatta la soluzione del problema. es. [[Esame Logica per l’Informatica|Lean]].

### Funzionali

Basati sulla nozione di funzione: risultato del programma = valore esplicito di un’espressione, definire le funzioni, come si fa l’applicazione e il meccanismo basico è la ricorsione. es. LISP, Scheme, ML, Haskell

### Logici

Basati su relazioni, risultato = valore di alcune variabili determinato da alcune relazioni. Programmare significa dire com’è fatta la soluzione.

## Esempio: calcolo del fattoriale

 Procedimento tipicamente iterativo, soluzione più spontanea con un linguaggio operativo.

```pascal
function Fatt(n: integer): integer;
	var
		i, acc: integer
	begin
		acc:=1;
		for i:=1 to n do
			acc:=acc*i;
		Fatt:=acc;
	end;
```

Definisce una funzione, usa la ricorsione.

```scheme
(define (fatt n)
	(cond [(= n 0) 1]
		[else (* n (fatt(-n 1)))]
))
```

Prolog:

```prolog
Fatt(0,1)
Fatt(N,Z) :- Fatt(N-1, Y), Z is Y*N
```

I linguaggi orientati agli oggetti sono un misto tra linguaggio imperativo e linguaggio dichiarativo. 

# Proprietà dei linguaggi

- **Turing-completo**: capace di calcolare tutte le funzioni che sono definibili con una macchina di Turing;
- I linguaggi dichiarativi sono generalmente più facili da capire, una volta capito il meccanismo generale;
- **Robustezza**: capacità del linguaggio di prevenire gli errori di programmazione: es. linguaggi tipati;
- **Generalità**: facilità con cui il linguaggio si presta a codificare algoritmi e soluzioni di problemi in campi diversi (domain-specific vs general purpose);
- **Standardizzazione**: l’esistenza di dialetti di un linguaggio. Questo va evitato per aumentare la compatibilità, per questo degli standard vengono definiti dall’ANSI e da ISO;
- **Portabilità**: capacità di poter scrivere lo stesso codice per più piattaforme senza doverlo cambiare.

# Implementare un linguaggio

## Implementazione interpretativa pura

Un linguaggio L da implementare, di cui realizzare la **macchina astratta** M_L; una macchina astratta M_o (macchina ospite) col suo linguaggio L_o.

P_r^L indica un programma P_r scritto nel linguaggio L. A P_r^L è associata una **funzione parziale** P^L sull'insieme dei dati che rappresenta la semantica del programma P_r^L.

M_L è realizzata scrivendo un **interprete** per L su Mo_Lo.

![image.png](UNIBO_ricky/secondo_anno/Linguaggi%20Di%20Programmazione/Appunti/image.png)

Buona flessibilità: facile generare strumenti di debug; più facile da realizzare (compilatore molto più complesso), occupa meno memoria perché non viene generato codice da memorizzare.

## Implementazione compilativa pura

I programmi in L sono **tradotti** in programmi equivalenti in L_o, traduzione effettuata da un altro programma C^La L, Lo, il compilatore da L a Lo scritto in La.

## Compilatore

![image.png](UNIBO_ricky/secondo_anno/Linguaggi%20Di%20Programmazione/Appunti/image%201.png)

Ovvero, il **compilatore** preserva la semantica del programma.

![image.png](UNIBO_ricky/secondo_anno/Linguaggi%20Di%20Programmazione/Appunti/image%202.png)

![image.png](UNIBO_ricky/secondo_anno/Linguaggi%20Di%20Programmazione/Appunti/image%203.png)

## Interpretazioni ibride

Di solito si fa una implementazione ibrida: prima si compila in un linguaggio intermedio che poi viene interpretato. Nelle implementazioni di tipo compilativo, l’interprete della macchina intermedia M_Li = interprete della macchina ospite M_Lo + opportuni meccanismi. In C la macchina intermedia la Mi è il supporto runtime che gestisce la memoria e l’I/O. Le soluzioni di tipo interpretativo prediligono l’efficienza mentre le soluzioni di tipo interpretativo predeligono la flessibilità e la portabilità.

# Come viene realizzato un compilatore

## Strumenti automatici

Strumenti per realizzare analizzatori lessicali (Lex) e sintattici (Yacc). Data una descrizione formale della sintassi producono codice che riconosce le stringhe sintatticamente legali.

## Implementazione via kernel

Per implementare L si 

Si implementa un opportuno sottoinsieme H di L, si usa H come linguaggio di implementazione. H è più vicino di L a quello della macchina ospite.

## Bootstrapping

Per realizzare un compilatore ne uso di altri specializzati per una particolare operazione e.g.

- Un compilatore C^Pascal Pascal, P-code;
- lo stesso compilatore tradotto in P-code: C^P-code Pascal, P-code;
- un interprete per P-code, scritto in Pascal: I^Pascal P-code.

Eseguire su Mo un programma P in Pascal su dati x:

// — formule

# Descrivere un linguaggio di programmazione

- Sintassi: regole di formazione;
- Semantica: attribuzione di significato a una frase;
- Pragmatica: in quale modo frasi corrette e sensate sono usate.
- Implementazione: come eseguire un linguaggio corretto rispettandone la semantica.

## Sintassi

### Aspetto lessicale

Parole che si possono usare, dizionari e strutture più complesse per i linguaggi artificiali. Descrizione attraverso regole grammaticali finite e frasi generate infinite.

## Semantica

Per frasi e parole devo sapere a che linguaggio appartengono, e il significato che gli attribuisco nel linguaggio di origine e di destinazione.

## Pragmatica

Insieme di regole che guidano l’uso (stile, standards e ordine).

## Implementazione

Eseguire una frase sintatticamente corretta rispettandone la semantica. Linguaggio L1 compilato in un linguaggio L0 e l’implementazione è corretta se preserva la semantica: il codice in L0 e in L1 calcolano la stessa identica funzione.

## Linguaggio formale

Parto da un alfabeto, definisco il lessico: insieme di sequenze finite (parole) costruite con simboli dell’alfabeto. Le frasi sono insieme di sequenze finite costruire con parole del lessico.

Un linguaggio formale L su A è un sottoinsieme di A* : L C= A* : A*=UA^n per n≥0 dove A^0 = {epsilon}. epsilon è la parola vuota composta da nessun carattere. E A^n+1 = AxA^n (concatenato) per n≥0 con AxA^n = {aw | a /in A e w /in A^n}.

A* è un insieme infinito contabile, equipotente all’insieme N.

## Notazioni e definizioni ausiliarie

- **Lunghezza di una parola**: |epsilon| = 0, |aw| = 1 + |w|, |abc| = 3;
- **Concatenazione**: x concatenata a y, xy è la parola ottenuta giustapponendo x e y;

// — sistema

- **Sottostringa** v di una stringa $w <=> \exists x,y \in A^* : w = x \lor y$, x e y possono essere epsilon:
- **Suffisso**: v è un suffisso di $w  sse \exists x \in A* : w = xv$
- **Prefisso**: v è prefisso di $w sse \exists x \in A* : w = vx$;
- **Potenza n-esima** di una stringa w: w^0 = epsilon, w^n+1 = ww^n \forall n≥0
- **Linguaggio L su alfabeto A**: L \sub A*:
Se A = {a} ⇒ \empty, {epsilon}, {a, aaa} sono ling. finiti.
L_1 = { a^n | n≥1} = A* \ {epsilon} = { a^n | n≥0 } è un linguaggio infinito.

# Operazioni sui linguaggi

## Concatenazione

${w \in A^* | w \notin L } = A^* / L$

Concatenazione ≠ prodotto cartesiano: non esiste il prodotto neutro, i due insiemi non sono sempre equipotenti perché valgono le leggi della concatenazione.

$$
L_1 ° L_2 = { (abc), (ac), (ab) },
L_1 x L_1 = { }
$$

## Esempi

$$
L_1 = { a^n | n => 0 }, L_2 = { b }

$$

$$
L_1 ° L_2 = { a^n b | n => 0 }
$$

# Potenza di un linguaggio

 $L^0 = { \varepsilon }$

$L^n+1 = L ° L^n \forall n ≥ 0$

## Chiusura/stella di kleene/ripetizione

$L^* = \cup L^n, n≥0$

$L^+ = \cup L^n, n ≥1$ (chiusura positiva)

# Rappresentazione finita di linguaggi

Se L è infinito, possiamo rappresentarla in un modo finito. Come possiamo determinare se una certa $w \in L$?

N = { 0,1,2,3,…} infinito contabile. Metodo di Peano: rappresentazione implicita tramite assioma:

$$
\frac {} {0 \in \N} => \frac{x \in \N}{S(x) \in \N}
$$

Per i linguaggi esistono 2 tecniche:

- Generativo/sintetico:
Linguaggio: insieme delle stringhe generate da una struttura finita detta GRAMMATICA (o struttura di frase);
- Riconoscitivo/analitico:
Linguaggio: insieme delle stringhe riconosciute da una struttura finita detta AUTOMA.

L’insieme di tutti i possibili linguaggi, l’insieme delle parti di A* non è un insieme numerabile ma è equipotente a $\N$. L’insieme di tutti gli A* è equipotente a $\R$. Le grammatiche o gli automi sono in quantità reali, posso elencarle tutte e ne ho tante quanti $\N$.

// screenshot dell’argomento diagonale di Cantor

# Definire infinitamente un linguaggio

Esempio 1: palindrome, es. abba.

$A = {a,b}, L = { \varepsilon, a,b,aa,bb,aba,bab,aaa,…,}$ come posso generare tutte le possibili palindrome?

può essere o la stringa epsilon, o ‘a’, o ‘b’, o ‘a “palindrome” a’ o ‘b “palindrome” b’. Può essere già palindrome e ci aggiunto lo stesso prefisso.

# Backus-Naur Form

$$
<P> ::== \varepsilon |a| |b| aPa| bPb
$$

P è detto simbolo non terminale e a,b, sono detti simboli terminali.

// screenshot alternativamente

## Come derivare una stringa?

$P -> \varepsilon |a| |b||aPa|bPb|$

P ⇒ aPa ⇒ abPba (ne estraggo che P = bPb e P = aPa) ⇒ abba cioè P ⇒* abba.

## Grammatica libera

Una grammatica libera da contesto è una quadrupla (NT, T, R, S) dove:

- NT: insieme finito di simboli non terminali,
- T: insieme di simboli terminali,
- S: simbolo iniziale,
- R: insieme finito di produzioni o regole della forma V → w dove $V \in NT, w \in (T \cup NT)^*$.

La parte sinistra della freccia è un singolo simbolo non terminale e la parte destra è una sequenza di simboli terminali. es: S → a|b|S+S|S*S|.

# Derivazioni

Data G = (NT,T,R,S) libera da contesto, diciamo che da v si può riscrivere in w v < = > w, sse:

 

$$
\frac{v = xAy, (A\to z)\in R, w = xzy} {v \to w}
$$

Da v si deriva w se esiste una sequenza finita di derivazioni immediate:

$$
\frac{}{v \to ^* v} \frac {v \to ^* w, w \to z}{v \to ^* z}
$$

$\to ^*$ è la chiusura riflessiva e transitiva della relazione $\to$.

Chiusura riflessiva e transitiva: regola in base alla quale, avendo un’operazione, la rendo riflessiva o transitiva.