[[Indice|← Sistemi Operativi]]

# Gestione della memoria

## Binding degli indirizzi
Il **binding** è l'associazione tra indirizzi logici usati dal programma e indirizzi fisici della memoria RAM. Può avvenire in tre momenti diversi:

### Durante la compilazione
Gli indirizzi restano fissi a ogni esecuzione; il codice generato è detto **assoluto**. Viene usato in contesti semplici come microcontrollori o porzioni del kernel, ma non è adatto alla multiprogrammazione.

![[Pasted image 20261119094058.png]]

Il compilatore conosce in anticipo l'indirizzo esatto in cui risiederà il programma in memoria. Di conseguenza inserisce l'indirizzo fisico definitivo `762` direttamente nell'istruzione `jal` già nel file eseguibile. Quando il programma viene caricato nell'intervallo tra 384 e 768, l'istruzione `jal 762` funziona senza dover applicare alcuna rilocazione.

### Durante il caricamento
Il compilatore genera codice **rilocabile**, con indirizzi relativi al program counter o a un registro di base. 

![[Pasted image 20261119101141.png]]

Il caricatore aggiorna tutti i puntatori e i riferimenti agli indirizzi in base all'indirizzo iniziale in cui il programma viene posizionato nella memoria centrale.

### Durante l'esecuzione
L'associazione viene posticipata al momento dell'accesso effettivo all'istruzione o al dato. Richiede il supporto hardware della memory management unit, o MMU, tramite registri base e limite oppure tabelle delle pagine. È l'approccio standard adottato nei sistemi operativi moderni con memoria virtuale.

---

## Memoria virtuale e paginazione

### Differenza tra TLB miss e page fault
Nei sistemi con memoria virtuale paginata:
- **TLB miss**:
  - La traduzione dell'indirizzo logico non è presente nella cache veloce della MMU, il translation lookaside buffer o TLB; la pagina può risiedere o no in memoria fisica.
  - La ricerca può essere gestita via hardware con scansione della tabella delle pagine da parte della MMU oppure via software con trap al kernel.
  - L'overhead temporale è contenuto: richiede pochi cicli di clock o un accesso alla RAM.
- **Page fault**:
  - La pagina richiesta non risiede nella memoria fisica, come segnalato dal bit di validità a zero nella entry della tabella delle pagine; la traduzione non è presente nella TLB.
  - La CPU solleva una trap hardware cedendo il controllo al sistema operativo.
  - Il sistema operativo deve individuare un frame libero, caricare la pagina dalla memoria di massa tramite un'operazione lenta di I/O nell'ordine dei millisecondi, aggiornare la tabella delle pagine e riavviare l'istruzione interrotta.

### Algoritmi di rimpiazzamento delle pagine
Quando tutti i frame fisici sono occupati e si verifica un page fault, il kernel deve selezionare una pagina da rimpiazzare:
**Algoritmo ottimo, MIN o OPT**:
- Rimpiazza la pagina che non verrà usata per il periodo di tempo più lungo in futuro.
- Non è realizzabile nei sistemi reali perché richiede la conoscenza del futuro, ma funge da limite teorico di riferimento.
**FIFO**:
- Rimpiazza la pagina presente in memoria da più tempo.
- È soggetto all'**anomalia di Belàdy**: all'aumentare dei frame fisici disponibili, il numero di page fault può paradossalmente aumentare anziché diminuire.
**Least Recently Used o LRU**:
- Rimpiazza la pagina non utilizzata da più tempo.
- Gode della proprietà di stack e non soffre dell'anomalia di Belàdy.
- L'algoritmo puro non viene impiegato nei sistemi operativi reali perché richiederebbe di aggiornare contatori hardware o strutture a ogni singolo accesso alla memoria, troppo costoso.
**Approssimazioni reali di LRU: algoritmo dell'orologio o second chance**:
- Utilizza un bit di riferimento $R$ impostato a 1 a ogni accesso alla pagina.
- Le pagine sono organizzate in un buffer circolare percorso da un puntatore. Se $R = 0$, la pagina viene selezionata per il rimpiazzo; se $R = 1$, il bit viene azzerato e il puntatore avanza concedendo una seconda possibilità.
- La variante **second chance migliorata** considera congiuntamente il bit di riferimento $R$ e il bit di modifica $M$:
 - Coppia $(0, 0)$: né usata di recente né modificata, candidata ideale al rimpiazzo senza scritture su disco.
 - Coppia $(0, 1)$: non usata di recente ma modificata, richiede salvataggio su swap.
 - Coppia $(1, 0)$: usata di recente ma pulita.
 - Coppia $(1, 1)$: usata di recente e modificata, candidata peggiore.
# Prestazioni speciali
## Loading dinamico
Consente di poter caricare alcune routine di libreria solo quando vengono richiamate.
**Vantaggi**: risparmio di memoria.
**Svantaggi**: può causare problemi di versioning.
## Linking
**Statico**: le routine di libreria vengono copiate subito in ogni programma che le usa, come `printf` in C. Eseguibili più pesanti.
## Dinamica dei processi: working set e thrashing
- **Principio di località**: i processi concentrano gli accessi su un sottoinsieme limitato di pagine durante ciascuna fase di calcolo, secondo località spaziale e temporale.
- **Working set $W(t, \Delta)$**: insieme delle pagine referenziate dal processo nell'intervallo temporale più recente di ampiezza $\Delta$.
- **Thrashing**:
  - Si manifesta quando la somma delle dimensioni dei working set di tutti i processi supera i frame di memoria fisica disponibili:
    $$\sum |W_i| > \text{Frame}_{\text{totali}}$$
  - I processi dedicano la maggior parte del tempo all'attesa del trasferimento di pagine da e verso il disco anziché all'esecuzione di codice utile, con conseguente crollo del throughput della CPU.
  - **Risoluzione del thrashing**: lo scheduler a medio termine del kernel sospende temporaneamente uno o più processi scaricandoli nella memoria secondaria, liberando i frame necessari per consentire agli altri processi di completare la propria esecuzione.
