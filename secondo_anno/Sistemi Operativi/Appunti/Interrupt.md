[[UNIBO_ricky/secondo_anno/Sistemi Operativi/Appunti/Sistemi operativi|← Sistemi Operativi]]

Date: February 19, 2026
Prof: Davoli
Created by: Riccardo Marchesini
Last updated time: February 19, 2026 5:28 PM

Meccanismo che permette l’interruzione del normale ciclo di esecuzione della CPU. Possono essere sia hardware che software, permettono di gestire efficientemente le risorse del calcolatore. Sono divisi per risorse, e.g., l’interrupt dei dischi, delle tastiere… . Esempi: systemcall, errori della memoria, divisioni per zero. Possono essere mascherati per rendere un processo non interrompibile. Alcuni interrupt sono non mascherabili e sono usati per situazioni critiche come il fallimento di un controller. L’interrupt più comune sono la fine delle operazioni di I/O.

**Interrupt request**: viene spedito al processore

**processore**: sospende le operazioni del processo corrente (altri processi che non c’entrano)

**salta** all’indirizzo di memoria contenente la routine di gestione dell’interrupt: l’**interrupt handler**, che gestisce in modo opportuno l’interrupt e ritorna il controllo al processo interrotto.

Dal punto di vista del processo utente, l’unico modo per vedere se c’è stato un interrupt è un’operazione particolarmente lunga, perchè sono invisibili.

![image.png](UNIBO_ricky/secondo_anno/Sistemi%20Operativi/Appunti/Interrupt/image.png)

Gli interrupts vanno in coda se ne arriva uno mentre se ne sta già eseguendo uno.

Prima di eseguire un interrupt vanno salvati almeno lo stato del processore e del registro `$PC`.

Nei S.O. moderni, il codice dell’S.O. entra in funzione come interrupt handler, sono gli interrupt che guidano l’avvicendamento dei processi. La rete è la risorsa che esegue più interrupt.

DMA: il controller parla con la RAM al posto che col processore.

La RAM, insieme ai registri, è l’unico spazio di memoria che può essere acceduto direttamente dal processore.

I dispotivi mappati in memoria non si adoperano con i registri di device, ma tramite la RAM, ad esempio un video grafico nei PC. Gestione semplice e lineare, necessita di sincronizzazione.

Negli SSD si scrive a banchi (numerosi blocchi) e si legge a blocchi. 

I registri sono nell’ordine di qualche decina. La cache della CPU accede più raramente al bus, rendendo le unità DMA più veloci/efficienti.

Alla partenza il processore è in modalità kernel, viene caricato il S.O. e si inizia ad eseguirlo. Tutte le volte che avviene uninterrupt, l’hardware passa da modalità utente a modalità kernel. Queste modalità permettono a basso livello di bloccare delle operazioni non permesse da user, bloccando l’interrupt.