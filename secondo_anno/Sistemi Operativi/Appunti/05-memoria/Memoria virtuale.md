# Gestione della memoria virtuale
La gestione della memoria virtuale permette ai processi di operare con uno spazio di indirizzamento logico svincolato dalla dimensione fisica della RAM, gestendo il trasferimento delle pagine tra disco e memoria principale.

> [!example]- Caso d'esame: quando evitare la memoria virtuale — Appello 2018-07-17 (g.2a)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2018-07-17-testo.pdf|scritto-2018-07-17 (g.2a)]]
>
> **Testo:**
> In quali casi è bene non usare la memoria virtuale?
>
> **Soluzione:**
> È opportuno evitare la paginazione su disco (o disattivarla tramite *page pinning* / `mlock`) nei seguenti contesti:
> - **sistemi hard real-time**, dove un eventuale *page fault* introdurrebbe ritardi di millisecondi incompatibili con il rispetto deterministico delle deadline;
> - **sistemi embedded/microcontrollori** semplici privi di MMU hardware o di memoria secondaria adeguata allo swap;
> - **aree critiche del kernel, buffer DMA e dati sensibili**: le routine di interrupt handler e i buffer usati dai controller DMA devono risiedere stabilmente in RAM fisica contigua, mentre chiavi crittografiche o password in chiaro non devono finire su disco nello swap per motivi di sicurezza.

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

> [!example]- Caso d'esame: differenza tra TLB miss e page fault — Appello 2018-01-22 (g.2b)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2018-01-22-testo.pdf|scritto-2018-01-22 (g.2b)]]
>
> **Testo:**
> Quale è la differenza fra TLB miss e page fault nella gestione della memoria virtuale?
>
> **Soluzione:**
> Un **TLB miss** indica semplicemente che la traduzione pagina $\to$ frame non è nella cache associativa TLB della CPU: la pagina può essere già regolarmente caricata in RAM, per cui la MMU (o una breve routine software) legge la *page table* in memoria centrale risolvendo la traduzione in poche decine di cicli senza accedere al disco. Un **page fault** si verifica invece quando la voce della *page table* ha il bit di validità/presenza a `0`: la pagina non è in RAM (o l'accesso è illegale), quindi scatta una *trap* al kernel, il processo viene sospeso e il SO deve leggere la pagina dal disco (milioni di cicli).

## Algoritmi di rimpiazzamento delle pagine
Quando si verifica un page fault e la memoria fisica è satura, il sistema operativo deve selezionare una pagina residente da rimuovere (vittima) per fare spazio alla nuova pagina. L'obiettivo primario degli algoritmi di rimpiazzamento è minimizzare la frequenza di page fault.

> [!example]- Caso d'esame: intervento del paginatore e dell'algoritmo di rimpiazzamento — Appelli 2018-05-28 (g.2a), 2019-09-13 (g.2c)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2018-05-28-testo.pdf|scritto-2018-05-28 (g.2a)]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2019-09-13-testo.pdf|scritto-2019-09-13 (g.2c)]]
>
> **Testo:**
> - *2018-05-28 (g.2a)*: A cosa serve e quando viene eseguito un algoritmo di rimpiazzamento?
> - *2019-09-13 (g.2c)*: In quali casi entra in funzione il paginatore in un sistema di memoria virtuale e quando viene richiamato l'algoritmo di rimpiazzamento?
>
> **Soluzione:**
> - Il **paginatore** (*pager*) entra in funzione in occasione dei *page fault* validi (per caricare in RAM una pagina assente da disco/swap nel *demand paging*, o gestire swap-out e pulizia asincrona delle pagine modificate).
> - L'**algoritmo di rimpiazzamento** viene richiamato quando il sistema deve allocare un frame fisico per una pagina richiesta ma **non ci sono frame liberi disponibili** (o il loro numero scende sotto la soglia minima del gestore di memoria), e serve a scegliere la *pagina vittima* da espellere minimizzando i futuri page fault.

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

> [!example]- Caso d'esame: difficoltà di implementazione di LRU — Appelli 2017-02-09 (g.2c), 2018-09-19 (g.2a)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2017-02-09-testo-generale.pdf|scritto-2017-02-09 (g.2c)]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2018-09-19-testo.pdf|scritto-2018-09-19 (g.2a)]]
>
> **Testo:**
> - *2017-02-09 (g.2c)*: Perché l'algoritmo di rimpiazzamento LRU non viene in pratica utilizzato nell'implementazione della memoria virtuale?
> - *2018-09-19 (g.2a)*: Perché per realizzare un servizio di memoria virtuale l'algoritmo di rimpiazzamento LRU è difficile da implementare?
>
> **Soluzione:**
> Un algoritmo di rimpiazzamento interviene solo ai *page fault*, ma **LRU** deve sapere l'ordine temporale esatto dell'ultimo accesso di *ogni pagina*, quindi richiederebbe un aggiornamento **a ogni singolo riferimento in memoria** (fetch di istruzioni e `load`/`store` di dati). Ciò implicherebbe o supporto hardware dedicato nella MMU per scrivere un timestamp a 64 bit / riordinare uno stack a ogni accesso di memoria, oppure un intervento software ad ogni accesso che rallenterebbe la CPU di ordini di grandezza.

> [!example]- Caso d'esame: equivalenza tra LIFO, MIN e LRU — Appello 2017-05-29 (g.1)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2017-05-29-testo.pdf|scritto-2017-05-29 (g.1)]]
>
> **Testo:**
> Trovare una stringa di riferimenti infinita (che usi un numero finito di pagine), se esiste, per la quale l'algoritmo LIFO (per il quale la pagina vittima è l'ultima caricata) e MIN si comportino esattamente nello stesso modo. Trovare una stringa di riferimenti infinita (che usi un numero finito di pagine), se esiste, per la quale l'algoritmo LIFO (per il quale la pagina vittima è l'ultima caricata) e LRU si comportino esattamente nello stesso modo.
>
> **Soluzione:**
> **Esistono entrambe** (anche in forma non banale, cioè generando infiniti page fault con un numero di pagine $M$ superiore al numero di frame $F$). Con $F = 3$ frame e $4$ pagine $\{1, 2, 3, 4\}$, la **medesima stringa periodica infinita**
> $$S = (1, 2, 3, 1, 2, 4)^\omega = 1, 2, 3, 1, 2, 4, 1, 2, 3, 1, 2, 4, \dots$$
> fa comportare esattamente allo stesso modo sia **LIFO e MIN**, sia **LIFO e LRU**:
> 1. I primi tre riferimenti `1, 2, 3` caricano le 3 pagine nei 3 frame; l'ultima pagina caricata è **`3`**.
> 2. I due riferimenti successivi `1, 2` sono *hit* in memoria: non cambiano l'ultima caricata (che resta `3`), rendono `1` e `2` più recenti di `3` per LRU, e precedono il successivo `1, 2` rendendo `3` la più lontana nel futuro per MIN!
> 3. Al riferimento `4` (page fault): i 3 algoritmi scelgono tutti **`3`** come vittima (ultima caricata per LIFO, meno recentemente usata per LRU, più lontana nel futuro per MIN). Lo stato diventa `{1, 2, 4}` con ultima caricata **`4`**.
> 4. I successivi `1, 2` sono di nuovo *hit*; all'arrivo di `3` (page fault), tutti e tre gli algoritmi espellono **`4`**, tornando esattamente allo stato iniziale `{1, 2, 3}` con ultima caricata `3`, ripetendo il ciclo all'infinito.

> [!example]- Caso d'esame: algoritmo MINREF rispetto a MIN e FIFO — Appello 2019-07-15 (g.1)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2019-07-15-testo.pdf|scritto-2019-07-15 (g.1)]]
>
> **Testo:**
> Sia dato l'algoritmo di rimpiazzamento `MINREF` che sceglie come pagina vittima quella che compare meno volte nella stringa dei riferimenti dall'inizio dell'esecuzione.
> - *1a)* mostrare una sequenza infinita nella quale `MINREF` si comporti come `MIN`. Mostrare come è stata costruita la sequenza.
> - *1b)* mostrare una sequenza infinita nella quale `MINREF` si comporti come `FIFO`. Mostrare come è stata costruita la sequenza.
> *(NB le sequenze infinite devono generare infiniti page fault).*
>
> **Soluzione:**
> Scegliamo $F = 2$ frame fisici e $3$ pagine $\{A, B, C\}$ (quindi ogni cambio tra $B$ e $C$ genera un nuovo page fault).
> - **1a) `MINREF = MIN`**: consideriamo la stringa periodica:
>   $$(A, A, B, A, A, C)^\omega = A, A, B, A, A, C, A, A, B, A, A, C, \dots$$
>   *Costruzione*: dopo il caricamento iniziale di `A` e `B`, `A` viene referenziata il doppio delle volte rispetto a `B` e `C`: al $k$-esimo ciclo `A` ha $4k + 2$ riferimenti cumulativi mentre `B` e `C` ne hanno al più $k$, quindi `MINREF` non rimuove mai `A` e alterna sempre la sostituzione tra `B` e `C`. Anche `MIN`, trovandosi subito davanti due riferimenti consecutivi ad `A` prima del successivo uso di `B` o `C`, mantiene sempre `A` e sostituisce l'altra pagina: le vittime e i page fault coincidono a ogni passo.
> - **1b) `MINREF = FIFO`**: consideriamo la stringa a blocchi di lunghezza strettamente crescente:
>   $$A^1, B^2, C^3, A^4, B^5, C^6, A^7, B^8, C^9, \dots$$
>   dove al passo $n \ge 1$ si ripete $n$ volte la stessa pagina ciclicamente in $\{A, B, C\}$.
>   *Costruzione*: ciascuna sequenza di ripetizioni genera esattamente un solo page fault al primo elemento del blocco (perché con 2 frame la pagina appena richiesta non è in memoria da due passi). Il numero totale di riferimenti accumulato dalla pagina corrente al passo $n$ è $S_n = n + S_{n-3}$, che è strettamente crescente con $n$ ($S_1=1, S_2=2, S_3=3, S_4=5, S_5=7, S_6=9, \dots$). Pertanto, al fault del passo $n$, le due pagine presenti in RAM sono quelle dei passi $n-2$ (entrata **prima**, vittima per FIFO) e $n-1$ (entrata **dopo**): poiché vale sempre $S_{n-2} < S_{n-1}$, anche `MINREF` sceglie sempre come vittima la pagina del passo $n-2$, comportandosi in modo identico a `FIFO` all'infinito.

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

> [!example]- Caso d'esame: perché Second Chance è preferito a LRU — Appello 2017-05-29 (g.2c)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2017-05-29-testo.pdf|scritto-2017-05-29 (g.2c)]]
>
> **Testo:**
> Perché nei sistemi reali l'algoritmo di rimpiazzamento second chance (orologio) viene preferito a LRU sebbene il primo non sia a stack e il secondo sì?
>
> **Soluzione:**
> Pur non essendo un algoritmo a stack (e quindi essendo teoricamente soggetto all'anomalia di Bélády), *Second Chance* richiede alla MMU soltanto il supporto di un singolo **reference bit** per pagina aggiornato a costo zero dall'hardware, e la gestione della lancetta avviene in software **solo in caso di page fault** a memoria piena. LRU puro richiederebbe invece di registrare timestamp o manipolare liste a ogni singolo accesso in memoria, risultando irrealizzabile ad alte prestazioni; nella pratica *Second Chance* approssima molto bene LRU con overhead trascurabile e l'anomalia di Bélády è rarissima sui carichi reali.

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

> [!example]- Caso d'esame: scopo e calcolo del working set — Appelli 2018-06-21 (g.2a), 2019-02-14 (g.2a), 2019-07-15 (g.2b)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2018-06-21-testo.pdf|scritto-2018-06-21 (g.2a)]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2019-02-14-testo.pdf|scritto-2019-02-14 (g.2a)]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2019-07-15-testo.pdf|scritto-2019-07-15 (g.2b)]]
>
> **Testo:**
> - *2018-06-21 (g.2a)*: A cosa serve e quando viene eseguito l'algoritmo di calcolo del working set?
> - *2019-02-14 (g.2a) / 2019-07-15 (g.2b)*: Il valore della "finestra" / il calcolo del working set dipende dall'algoritmo di rimpiazzamento utilizzato? Perché?
>
> **Soluzione:**
> - **Scopo e frequenza di esecuzione**: il calcolo del *working set* serve a stimare l'insieme di pagine di cui ogni processo ha effettivamente bisogno nella fase corrente per assegnargli un numero adeguato di frame ed evitare il thrashing (verificando $\sum WSS_i \le \text{Frame}_{\text{totali}}$). Nei sistemi reali viene eseguito periodicamente tramite interrupt di timer (a intervalli di tempo virtuale del processo, aggiornando bit di storia a partire dal *reference bit*).
> - **Indipendenza dall'algoritmo di rimpiazzamento**: **no**, il working set $W(t, \Delta)$ e la scelta della finestra $\Delta$ **non dipendono** dall'algoritmo di rimpiazzamento (né dal numero di frame allocati): il working set è una proprietà intrinseca della sequenza di riferimenti generata dal processo nel proprio spazio logico durante una finestra temporale $\Delta$.

> [!example]- Caso d'esame: calcolo del working set e rilevazione di thrashing — Appello 2017-07-17 (g.1)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2017-07-17-testo.pdf|scritto-2017-07-17 (g.1)]]
>
> **Testo:**
> Sia data la seguente funzione:
> ```c
> void shift_first(char *a) {
>     int i;
>     for (i=0; i<95; i++)
>         a[i * 1024] = a[(i+5) * 1024];
> }
> ```
> In un sistema con pagine da `1K` ci sono tre processi che stanno contemporaneamente eseguendo la funzione `shift_first`. I tre processi non condividono dati. Nell'ipotesi che sia il codice sia lo stack siano in segmenti non gestiti dalla memoria virtuale calcolare il working set complessivo con ampiezza di finestra `10`, `20` e `30`. Se ci sono `45` frame di memoria siamo in presenza di thrashing o no?
>
> **Soluzione:**
> Poiché ogni pagina è da `1024` byte (`1K`) e `char` occupa `1` byte, all'iterazione `i` l'istruzione accede prima in lettura alla pagina `i + 5` (`a[(i+5)*1024]`) e poi in scrittura alla pagina `i` (`a[i*1024]`). Ogni iterazione genera quindi **2 riferimenti** su pagine distinte: `(5, 0), (6, 1), (7, 2), ...` (a regime, una finestra di $\Delta = 2k$ riferimenti copre $k$ iterazioni consecutive `i..i+k-1` accedendo all'insieme contiguo di pagine $\{i, i+1, \dots, i+k+4\}$). Poiché i 3 processi non condividono dati, il working set complessivo è $D = 3 \times WSS$:
> - **Finestra $\Delta = 10$ riferimenti** ($5$ iterazioni, es. pagine `{0..9}`):
>   $WSS = 10$ pagine per processo $\implies D = 3 \times 10 = \mathbf{30} \le 45 \implies$ **NO thrashing**.
> - **Finestra $\Delta = 20$ riferimenti** ($10$ iterazioni, es. pagine `{0..14}` perché le pagine `5..9` si sovrappongono):
>   $WSS = 15$ pagine per processo $\implies D = 3 \times 15 = \mathbf{45} = 45 \implies$ **NO thrashing** (si satura esattamente tutta la RAM disponibile: siamo al limite critico).
> - **Finestra $\Delta = 30$ riferimenti** ($15$ iterazioni, es. pagine `{0..19}`):
>   $WSS = 20$ pagine per processo $\implies D = 3 \times 20 = \mathbf{60} > 45 \implies$ **SÌ, siamo in presenza di thrashing**.

> [!example]- Caso d'esame: area di swap, carico della CPU e contromisure al thrashing — Appelli 2017-06-19 (g.2a), 2018-02-12 (g.2b), 2019-01-15 (g.2c), 2019-05-18 (g.2a), 2020-01-15 (g.2b), 2020-02-20 (g.2b), 2021-05-26 (g.2a)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2017-06-19-testo.pdf|scritto-2017-06-19 (g.2a)]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2018-02-12-testo.pdf|scritto-2018-02-12 (g.2b)]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2019-01-15-testo.pdf|scritto-2019-01-15 (g.2c)]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2019-05-18-testo.pdf|scritto-2019-05-18 (g.2a)]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2020-01-15-testo.pdf|scritto-2020-01-15 (g.2b)]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2020-02-20-testo.pdf|scritto-2020-02-20 (g.2b)]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2021-05-26-testo.pdf|scritto-2021-05-26 (g.2a)]]
>
> **Testo:**
> - *2017-06-19 (g.2a)*: Perché aumentando la dimensione dell'area di memoria secondaria usata dalla memoria virtuale si corre rischio di thrashing?
> - *2019-05-18 (g.2a)*: Quando un sistema è in thrashing il carico della CPU (o delle CPU) è alto o basso, perché?
> - *2018-02-12 (g.2b)*: Quali contromisure sono necessarie quando la somma dei working set dei processi attivi supera il numero di frame della memoria presenti in un sistema che adotta allocazione globale della memoria primaria?
> - *2019-01-15 (g.2c) / 2020-01-15 (g.2b) / 2020-02-20 (g.2b) / 2021-05-26 (g.2a)*: Per risolvere una situazione di thrashing occorre terminare forzatamente processi o è sufficiente sospendere/bloccare l'esecuzione di qualche processo e riattivarli successivamente? Perché sospendere processi risolve il thrashing?
>
> **Soluzione:**
> - **Rischio con swap troppo grande (`2017-06-19 g.2a`)**: uno spazio di swap molto più capiente della RAM permette di avviare e mantenere ammessi contemporaneamente troppi processi rispetto ai frame fisici effettivamente disponibili, portando la somma dei working set oltre la capacità della RAM e innescando continuo paging incrociato.
> - **Carico della CPU durante il thrashing (`2019-05-18 g.2a`)**: il carico utile della CPU è **molto basso** (mentre il disco di swap è al 100%), perché quasi tutti i processi generano immediatamente *page fault* e rimangono bloccati in coda di attesa sull'I/O del paginatore.
> - **Contromisura (`2018-02-12`, `2019-01-15`, `2020-01-15`, `2020-02-20`, `2021-05-26`)**: **non è necessario terminare forzatamente i processi** (l'uccisione forzata serve solo a memoria virtuale completamente esaurita); è sufficiente **sospendere temporaneamente alcuni processi (*swap-out*)** tramite lo scheduler a medio termine, scaricandone le pagine su memoria secondaria. Riducendo il grado di multiprogrammazione, i frame liberati permettono ai processi rimasti attivi di contenere interamente il proprio *working set* in RAM e completare rapidamente l'esecuzione senza continui *page fault*; una volta liberata la memoria, i processi sospesi possono essere riattivati (*swap-in*).