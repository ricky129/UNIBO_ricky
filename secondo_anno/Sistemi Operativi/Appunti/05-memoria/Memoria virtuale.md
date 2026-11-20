# Gestione della memoria virtuale
La gestione della memoria virtuale permette ai processi di operare con uno spazio di indirizzamento logico svincolato dalla dimensione fisica della RAM, gestendo il trasferimento delle pagine tra disco e memoria principale.

## Differenza tra TLB miss e page fault
Nei sistemi con memoria virtuale paginata:
- **TLB miss**:
  - La traduzione dell'indirizzo logico non è presente nella cache veloce della MMU, il translation lookaside buffer (TLB); la pagina può risiedere o no in memoria fisica.
  - La ricerca può essere gestita via hardware con scansione della tabella delle pagine da parte della MMU oppure via software con trap al kernel.
  - L'overhead temporale è contenuto: richiede pochi cicli di clock o un accesso alla RAM.
- **Page fault**:
  - La pagina richiesta non risiede nella memoria fisica, come segnalato dal bit di validità a zero nella entry della tabella delle pagine; la traduzione non è presente nella TLB.
  - La CPU solleva una trap hardware cedendo il controllo al sistema operativo.
  - Il sistema operativo individua un frame libero, carica la pagina dalla memoria di massa tramite un'operazione lenta di I/O (ordine dei millisecondi), aggiorna la tabella delle pagine e riavvia l'istruzione interrotta.

## Algoritmi di rimpiazzamento delle pagine
Quando si verifica un page fault e la memoria fisica è satura, il sistema operativo deve selezionare una pagina residente da rimuovere (vittima) per fare spazio alla nuova pagina. L'obiettivo primario degli algoritmi di rimpiazzamento è minimizzare la frequenza di page fault.

### Algoritmo ottimo (MIN o OPT)
- Rimpiazza la pagina che non verrà usata per il periodo di tempo più lungo in futuro.
- Non è realizzabile nei sistemi reali perché richiede la conoscenza del futuro, ma funge da limite teorico di riferimento ideale per valutare gli altri algoritmi.

### Algoritmo FIFO (*First-In First-Out*)
- Rimpiazza la pagina presente in memoria da più tempo.
- È soggetto all'**anomalia di Bélády**: all'aumentare dei frame fisici disponibili, il numero di page fault può paradossalmente aumentare anziché diminuire.

### Anomalia di Bélády
In alcuni algoritmi di rimpiazzamento, come FIFO, l'aumento dei frame di memoria fisica assegnati a un processo non garantisce una riduzione dei page fault e può, paradossalmente, farli aumentare per determinate stringhe di riferimenti.
Il punto fondamentale dell'anomalia non è che un sistema con più frame abbia sempre più fallimenti di pagina, bensì che l'algoritmo non preserva la proprietà di inclusione (*stack algorithm*), rendendo l'andamento dei page fault non monotonico rispetto al numero di frame.

### Algoritmo LRU (*least recently used*)
L'algoritmo LRU seleziona come vittima la pagina che non viene referenziata da più tempo. Si basa sul principio di località temporale: una pagina usata di recente verrà probabilmente riutilizzata a breve, mentre una non usata da molto tempo è una buona candidata alla sostituzione.
LRU appartiene alla classe degli algoritmi a stack: l'insieme delle $m$ pagine residenti per un'allocazione di $m$ frame è sempre un sottoinsieme delle $m+1$ pagine residenti se si disponesse di $m+1$ frame. Di conseguenza, LRU non soffre mai dell'anomalia di Bélády.

![[Pasted image 20261119174330.png]]

L'implementazione teorica pura di LRU richiede supporto hardware avanzato e presenta costi elevati:
- **Contatori e timestamp**: la MMU registra un timestamp o incrementa un contatore globale a ogni accesso alla pagina nella tabella delle pagine. Per trovare la vittima occorre scandire l'intera tabella cercando il valore minimo, operazione con costo $O(n)$, oltre alla necessità di gestire l'overflow del contatore.
- **Implementazione con stack**: le pagine in memoria sono collegate in uno stack (tipicamente una lista doppiamente concatenata). A ogni accesso, la pagina viene estratta dalla sua posizione e spostata in cima. La pagina usata meno di recente si trova sempre sul fondo e viene individuata in tempo $O(1)$. Tuttavia, ogni accesso alla memoria richiede l'aggiornamento di un massimo di sei puntatori, con un overhead proibitivo se gestito solo via software.

### Approssimazioni di LRU

#### Algoritmo dell'orologio (second chance)
Utilizza un bit di riferimento $R$ impostato a 1 a ogni accesso alla pagina:
- Le pagine sono organizzate in un buffer circolare percorso da un puntatore.
- Se $R = 0$, la pagina viene selezionata per il rimpiazzo; se $R = 1$, il bit viene azzerato e il puntatore avanza concedendo una seconda possibilità.
- La variante **second chance migliorata** considera congiuntamente il bit di riferimento $R$ e il bit di modifica $M$:
  - $(0, 0)$: né usata di recente né modificata, candidata ideale al rimpiazzo senza scritture su disco.
  - $(0, 1)$: non usata di recente ma modificata, richiede salvataggio su swap prima di liberare il frame.
  - $(1, 0)$: usata di recente ma pulita.
  - $(1, 1)$: usata di recente e modificata, candidata peggiore da sostituire solo in estrema necessità.

#### Algoritmo di aging
Poiché i registri contatori hanno dimensione finita e le CPU eseguono miliardi di accessi al secondo, un contatore globale raggiunge rapidamente la capienza massima andando in overflow (*wraparound* a zero). Questo causa due problemi critici:
1. **Inversione dell'ordinamento temporale**: una pagina consultata subito dopo l'azzeramento riceve un contatore prossimo allo zero, venendo scambiata per la più vecchia pur essendo la più recente.
2. **Espulsione errata**: pagine ad altissima frequenza d'uso vengono rimosse dalla memoria, degradando le prestazioni.

Per evitare questi problemi senza l'onere dello stack completo, i sistemi operativi adottano l'**algoritmo di aging** combinando bit di riferimento hardware e registri a scorrimento software.

#### Bit di riferimento
A ogni voce della tabella delle pagine è associato un bit di riferimento $R$:
- **Aggiornamento hardware**: la MMU imposta automaticamente $R = 1$ a ogni lettura o scrittura della pagina corrispondente.
- **Reset periodico**: a intervalli regolari, cadenzati dal timer di sistema, il sistema operativo legge il valore di $R$ e lo azzera ($R = 0$).

#### Registro a scorrimento
Il sistema operativo mantiene per ogni pagina un registro a dimensione fissa, solitamente a 8 bit, che traccia la storia recente degli accessi.
A ogni tick del timer, il sistema esegue in sequenza per ciascuna pagina:
1. **Scorrimento a destra**: sposta tutti i bit del registro di una posizione verso destra, scartando il bit meno significativo.
2. **Inserimento del valore recente**: inserisce il bit di riferimento $R$ nella posizione più a sinistra (bit più significativo).
3. **Azzeramento del bit di riferimento**: reimposta $R = 0$ in vista dell'intervallo successivo.

#### Selezione della pagina vittima
- Una pagina acceduta nell'ultimo intervallo riceve un bit `1` in posizione più significativa, assumendo un valore numerico alto (ad esempio `10000000` in binario).
- Una pagina non acceduta da diversi cicli vede i bit più a sinistra riempirsi di `0`, assumendo un valore basso (ad esempio `00000001` o `00000000`).

In presenza di un page fault:
- Il sistema operativo interpreta il registro di ogni pagina come un intero senza segno.
- Seleziona come vittima la pagina con il **valore numerico più basso**, corrispondente alla pagina referenziata meno di recente nell'orizzonte temporale considerato.

L'aging elimina il problema dell'overflow e offre un'approssimazione efficiente ed economica di LRU.

## Politiche di allocazione dei frame
Le politiche di allocazione determinano quanti frame di memoria fisica assegnare a ciascun processo attivo nel sistema.
- **Allocazione locale**: a ogni processo è assegnato un numero prefissato di frame. In caso di page fault, la pagina vittima viene scelta esclusivamente tra quelle del processo stesso. Questa politica garantisce isolamento ma è poco flessibile se le esigenze di memoria cambiano nel tempo.
- **Allocazione globale**: tutti i processi competono per l'insieme comune dei frame disponibili in memoria fisica. Un page fault può rimpiazzare una pagina appartenente a un altro processo. Offre maggiore flessibilità e utilizzo ottimale della RAM, ma in situazioni di sovraccarico può innescare il thrashing.

## Dinamica dei processi: working set e thrashing
- **Principio di località**: i processi concentrano gli accessi su un sottoinsieme limitato di pagine durante ciascuna fase di calcolo, secondo località spaziale e temporale.
- **Working set $W(t, \Delta)$**: insieme delle pagine referenziate dal processo nell'intervallo temporale più recente di ampiezza $\Delta$.
- **Thrashing**:
  - Si manifesta quando la somma delle dimensioni dei working set di tutti i processi supera i frame di memoria fisica disponibili:
    $$\sum |W_i| > \text{Frame}_{\text{totali}}$$
  - I processi dedicano la maggior parte del tempo all'attesa del trasferimento di pagine da e verso il disco anziché all'esecuzione di codice utile, con conseguente crollo del throughput della CPU.
  - **Risoluzione del thrashing**: lo scheduler a medio termine del kernel sospende temporaneamente uno o più processi scaricandoli nella memoria secondaria (swap out), liberando i frame necessari per consentire agli altri processi di completare la propria esecuzione.