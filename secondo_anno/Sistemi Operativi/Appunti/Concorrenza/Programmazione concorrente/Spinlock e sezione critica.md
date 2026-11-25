[[Indice|← Sistemi Operativi]]

# Funzionamento degli spinlock
Uno **spinlock** è una quasi sezione critica realizzata mediante speciali istruzioni hardware del processore che eseguono due azioni in modo atomico, come lettura e scrittura oppure test e scrittura.
Il meccanismo classico si basa sull'istruzione **Test & Set**, definita come `TS(x, y) := < y = x; x = 1 >`, la quale salva in `y` il valore precedente di `x` e imposta `x` a `1` in un unico passo indivisibile. Per proteggere una sezione critica si usa una variabile condivisa `lock` inizializzata a `0`:
- **Ingresso**: ciascun processo esegue un ciclo di attesa attiva, `do { TS(lock, vp); } while (vp);`, finché non trova `lock` uguale a `0`.
- **Uscita**: al termine della sezione critica il processo rimette `lock = 0` per consentire l'accesso a un altro processo.
Oltre a `Test & Set` esistono altre istruzioni speciali analoghe, tra cui `fetch&set`, `compare&swap` e `swap`.
# Proprietà, vantaggi e svantaggi
Lo schema basato su `Test & Set` garantisce tre proprietà fondamentali:
- **Mutua esclusione**: entra nella sezione critica solo il processo che riesce per primo a impostare il lock.
- **Assenza di deadlock**: il primo processo che esegue l'istruzione atomica entra senza bloccarsi.
- **Assenza di ritardi non necessari**: un processo che si trova al di fuori della sezione critica non ostacola l'ingresso degli altri.
I **vantaggi** principali di questo approccio hardware sono l'applicabilità a qualsiasi numero di processi sia su macchine monoprocessore sia su sistemi multiprocessore, la semplicità di verifica e la possibilità di gestire sezioni critiche multiple associando una variabile distinta a ciascuna.
Gli **svantaggi** sono invece tre:
- **Busy waiting**: i processi in attesa continuano a eseguire il ciclo consumando inutilmente tempo del processore.
- **Possibile starvation**: la semplice istruzione hardware non garantisce l'*eventual entry* ed è quindi esposta a rischio di attesa indefinita, a meno di non introdurre assunzioni ulteriori.
- **Complessità d'uso**: gli spinlock risultano comunque scomodi e rischiosi da usare direttamente nella programmazione applicativa.
# Quando usare gli spinlock
- **Quando non convengono**: non vanno usati per proteggere direttamente intere sezioni critiche lunghe a livello utente, perché l'attesa attiva spreca cicli di CPU ed è una tecnica da evitare quando possibile. Inoltre, negli esercizi con primitive di livello superiore come semafori, monitor e message passing, il busy waiting non va mai utilizzato.
- **Quando convengono e sono necessari**: sono indispensabili **all'interno del sistema operativo**, in particolare sui **sistemi multiprocessore SMP**, per implementare le brevi sezioni critiche interne alle operazioni `P` e `V` dei semafori o negli interrupt handler, come approfondito in [[Architettura OS]]. Poiché le sezioni critiche di `P` e `V` durano pochissimo, risultano quasi sempre libere e l'attesa attiva si verifica molto raramente.
# Alternative agli spinlock
## Disabilitazione degli interrupt
- **Come funziona**: nei sistemi a singolo processore l'avvicendamento tra processi avviene tramite interrupt; disabilitandoli all'ingresso della sezione critica e riabilitandoli all'uscita si impedisce qualsiasi cambio di contesto.
- **Quando conviene**: è utile dentro il kernel su **sistemi uniprocessore** per proteggere le brevi operazioni `P` e `V` dei semafori, avendo cura di riabilitare gli interrupt prima di sospendere un processo.
- **Quando no**: è altamente pericolosa se lasciata ai processi utente, riduce il grado di reattività del processore e **non funziona sui sistemi multiprocessore**.
## Algoritmo di Dekker
- **Come funziona**: garantiscono tutte le proprietà di correttezza usando esclusivamente variabili condivise e le normali operazioni atomiche di lettura e scrittura in memoria.
- **Quando conviene**: hanno grande valore didattico e possono teoricamente proteggere le sezioni critiche interne dei semafori.
- **Quando no**: nella pratica non convengono perché sono complesse, soggette a errori e si basano comunque sul busy waiting, sprecando tempo del processore.
```c
// Processo P (simmetrico per Q)
needp = true;
turn = Q;
while (needq && turn != P);
/* critical section */
needp = false;
```
- **needp** **e** **needq** cambiano a ogni richiesta di ingresso e vengono rimesse a `false` appena il processo esce dalla sezione critica.
- **turn** viene inizializzata a `P` e **non cambia quando un processo chiede di entrare**, ma soltanto **alla fine** della sezione critica, quando chi esce cede il turno all'altro.
### Funzionamento
Per il processo **P**, il comportamento è il seguente, mentre per **Q** è perfettamente simmetrico:
1. **Dichiarazione di intento**: **P** imposta `needp = true` per segnalare che vuole accedere alla sezione critica.
2. **Controllo dell'altro processo**: **P** verifica il ciclo `while (needq)`. Se `needq` è `false`, **P** entra subito nella sezione critica.
3. **Gestione del conflitto tramite** **turn**: se anche **Q** vuole entrare, **P** controlla `if (turn == Q)`.
    - Se il turno è di **Q**, **P** rinuncia temporaneamente ponendo `needp = false`, attende in busy waiting con `while (turn == Q);` finché il turno non torna a **P**, e poi reimposta `needp = true`.
    - Se il turno è già di **P**, **P** mantiene `needp = true` e continua a controllare `while (needq)` finché **Q** non abbassa il proprio flag.
4. **Uscita**: terminata la sezione critica, **P** imposta `needp = false` e cede il turno all'altro processo con `turn = Q`.
## Peterson per due processi
Proposto da Peterson nel 1981, risolve lo stesso problema dell'algoritmo di Dekker in modo **più semplice e lineare**, risultando anche più facile da estendere a più **processi**.
Variabili condivise
- **needp** **e** **needq**: booleani inizializzati a `false`.
- **turn**: intero condiviso.
### Funzionamento
Per il processo **P**, con codice simmetrico per **Q**:
1. **Protocollo di ingresso**: **P** dichiara di voler entrare impostando `needp = true`, e subito dopo lascia cortesemente la precedenza all'altro processo ponendo `turn = Q`.
2. **Attesa attiva**: **P** esegue `while (needq && turn != P);`. Resta bloccato solo se **entrambi** i processi vogliono entrare e, allo stesso tempo, il turno appartiene all'altro.
3. **Protocollo di uscita**: al termine della sezione critica, **P** imposta `needp = false`.

```c
// Processo P (simmetrico per Q)
needp = true;
turn = Q;
while (needq && turn != P);
/* critical section */
needp = false;
```
## Semafori
- **Come funziona**: sono primitive offerte dal sistema operativo che sospendono il processo richiedente in una coda invece di lasciarlo ciclare a vuoto; con una politica di risveglio FIFO garantiscono anche l'assenza di starvation. Per la trattazione completa vedi [[Semafori]].
- **Quando conviene**: sono lo strumento di base per sincronizzare processi e proteggere sezioni critiche di qualsiasi durata, poiché confinano il potenziale busy waiting solo alle brevissime operazioni interne di `P` e `V`.
- **Quando no**: rimangono di livello basso, quindi è facile commettere errori di programmazione, ad esempio dimenticando o scambiando gli ordini di rilascio della mutua esclusione.
## Monitor
- **Come funziona**: sono costrutti integrati nel linguaggio di programmazione che assicurano automaticamente la mutua esclusione sulle procedure di interfaccia, gestendo l'attesa tramite variabili di condizione e operazioni `wait()` e `signal()`. Per la trattazione completa vedi [[Monitor]].
- **Quando conviene**: convengono quando si cerca un livello di astrazione più alto e sicuro rispetto ai semafori, evitando la gestione manuale dei blocchi d'ingresso e di uscita.
- **Quando no**: non sono utilizzabili ovunque perché pochi linguaggi di larga diffusione li supportano nativamente, con la nota eccezione di Java.
## Message passing
- **Come funziona**: i processi cooperano scambiandosi messaggi tramite primitive di invio e ricezione sincrone o asincrone, senza condividere memoria. Per la trattazione completa vedi [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Appunti/Concorrenza/Message passing/Appunti|Message passing]].
- **Quando conviene**: rappresenta il meccanismo più diffuso in generale, particolarmente adatto a processi che cooperano comunicando, a sistemi distribuiti e ad architetture a microkernel.
- **Quando no**: può risultare meno efficiente rispetto alla memoria condivisa, perché richiede di copiare i dati tra spazi di indirizzamento separati.
# Casi d'esame e materiale collegato
> [!example]- Caso d'esame: istruzioni atomiche sostitutive di test&set, appello 2017-06-19, esercizio c.2
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2017-06-19-testo.pdf|scritto 2017-06-19, c.2]]
>
> **Testo:**
> Quali fra le seguenti funzioni possono essere usate al posto della `test&set` per realizzare un servizio di spinlock in un sistema nel quale la scrittura di una variabile globale non sia una funzione atomica?
> - `i) foo(a,b,c): <if (random(0,1)) {a=b; b=c} else {c=b; b=a}>` dove `random(0,1)` genera a caso un valore `0` o `1`;
> - `ii) bar(a,b): <x=a & 1; a = (a >> 1) | b << 31; b = x>`.
> In tutte le funzioni i parametri sono passati per indirizzo.
>
> **Soluzione:**
> Poiché nel sistema nemmeno la scrittura di una variabile globale è atomica, **sia il protocollo di ingresso sia quello di uscita** devono modificare la variabile condivisa `lock` esclusivamente tramite le primitive atomiche fornite, operando per il resto solo su variabili locali private al processo. **Entrambe le funzioni possono essere utilizzate**, assumendo per `bar` interi senza segno a 32 bit con shift destro logico:
> - **Funzione `foo`**: si usa `lock = 0` per indicare risorsa libera e `lock = 1` per risorsa occupata, passando `lock` come **secondo parametro**, cioè `b`.
>   - *Ingresso*: si impostano due variabili locali `v1 = 1` e `v2 = 1` e si esegue `foo(&v1, &lock, &v2)`. Qualunque sia l'esito di `random(0, 1)`, `lock` viene impostato atomicamente a `1` e il vecchio valore di `lock` viene copiato in `v1` oppure in `v2`: se `lock` valeva `0`, dopo la chiamata una delle due variabili locali vale `0` (`v1 == 0 || v2 == 0`) e il processo entra; se `lock` valeva già `1`, entrambe restano `1` (`v1 == 1 && v2 == 1`) e il processo ripete il ciclo.
>   - *Uscita*: non potendo assegnare `lock = 0` direttamente in modo non atomico, si inizializzano due variabili locali `z1 = 0` e `z2 = 0` e si invoca `foo(&z1, &lock, &z2)`, che in entrambi i rami pone atomicamente `lock = 0`.
> ```c
> int lock = 0;
>
> void enter(int *lock) {
>     int v1, v2;
>     do {
>         v1 = 1;
>         v2 = 1;
>         foo(&v1, lock, &v2);
>     } while (v1 == 1 && v2 == 1);
> }
>
> void leave(int *lock) {
>     int z1 = 0, z2 = 0;
>     foo(&z1, lock, &z2);
> }
> ```
> - **Funzione `bar`**: agisce su `a` come un **registro a scorrimento a 32 bit**, estraendo il bit meno significativo `a & 1` in `b` e inserendo il bit `b & 1` nella posizione più significativa `31`, dove con `uint32_t` l'operazione `>> 1` è uno shift logico che non duplica il bit di segno. Si mantiene l'invariante per cui nella parola `lock` è presente **un singolo bit a `1`** quando la sezione critica è libera e **tutti i 32 bit a `0`** quando un processo è in sezione critica, cioè $\text{popcount}(\text{lock}) + \#\text{processi in sezione critica} = 1$, inizializzando `uint32_t lock = 1`.
>   - *Ingresso*: il processo pone `v = 0` e ripete `bar(&lock, &v)` finché non estrae il gettone `v == 1`. Quando il bit `1` raggiunge la posizione `0`, il primo processo che esegue `bar` riceve `v = 1` e azzera `lock` a `0x00000000`; tutte le chiamate successive con `v = 0` lasciano `lock` a zero e ricevono `v = 0`.
>   - *Uscita*: l'unico processo in sezione critica, mentre `lock == 0`, pone `v = 1` e chiama una sola volta `bar(&lock, &v)`, reinserendo un unico bit `1` in posizione `31` (`0x80000000`). Nei successivi al più 32 tentativi con `v = 0`, il gettone scorre verso destra fino al bit `0` sbloccando esattamente un processo. Cioè per 32 tentativi non si sa se la sezione critica è occupata, ma al 33esimo lo si sa per certo, e si è comunque bloccati fuori finché il processo dentro non chiama il metodo di uscita. Se invece `a` fosse un `int` a 32 bit con segno e shift destro aritmetico, il bit `1` in posizione `31` verrebbe propagato a ogni shift violando l'unicità del gettone e `bar` non sarebbe utilizzabile.
> ```c
> uint32_t lock = 1;
>
> void enter(uint32_t *lock) {
>     uint32_t v;
>     do {
>         v = 0;
>         bar(lock, &v);
>     } while (v == 0);
> }
>
> void leave(uint32_t *lock) {
>     uint32_t v = 1;
>     bar(lock, &v);
> }
> ```

- **Sorgenti di laboratorio su soluzioni software**: [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Laboratorio/C/Davoli/20251009/dekker_peterson_race/dekker.c|dekker.c]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Laboratorio/C/Davoli/20251009/dekker_peterson_race/dekker1.c|dekker1.c]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Laboratorio/C/Davoli/20251009/dekker_peterson_race/dekker2.c|dekker2.c]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Laboratorio/C/Davoli/20251009/dekker_peterson_race/dekker3.c|dekker3.c]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Laboratorio/C/Davoli/20251009/dekker_peterson_race/dekker4.c|dekker4.c]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Laboratorio/C/Davoli/20251009/dekker_peterson_race/peterson.c|peterson.c]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Laboratorio/C/Davoli/20251009/dekker_peterson_race/peterson_multi.c|peterson_multi.c]].
- **Domande di teoria collegate**: [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/Domande/domande_concorrenza.md|domande_concorrenza.md]].
