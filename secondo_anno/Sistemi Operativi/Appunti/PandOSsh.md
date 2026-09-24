[[UNIBO_ricky/secondo_anno/Sistemi Operativi/Appunti/Sistemi operativi|← Sistemi Operativi]]

Date: November 20, 2025
Prof: Tutors
Created by: Riccardo Marchesini
Last updated time: December 16, 2025 5:01 PM

fase 2

6 gennaio, 6 aprile, 17 maggio

fase 3

17 maggio, 5 luglio, 30 agosto

Singolo processore, architettura RISC V.

![image.png](UNIBO_ricky/secondo_anno/Sistemi%20Operativi/Appunti/PandOSsh/image.png)

Modello già fatto, da implementare le funzionalità, file di test già fatto. Nel file da scaricare c’è un modulo `list.h` che implementa delle liste generiche.

`pcb_t`:

- **Struttura della Lista:** Si tratta di una **lista doppiamente collegata e circolare** (Doubly Linked Circular List). Non esiste un nodo "padre" nel senso di gerarchia, ma un nodo "sentinella" (o `head`) che rappresenta l'inizio della lista;
- **Inizializzazione:** Una nuova lista si crea dichiarando una `struct list_head` (es. `ready_queue`) e inizializzandola in modo che i suoi puntatori `next` e `prev` puntino a se stessi (lista vuota). Spesso si usa la macro `MK_LIST` o `INIT_LIST_HEAD`;
- **Inserimento (`list_add`):** Per aggiungere un PCB alla lista, si utilizza una funzione (solitamente `list_add` o `list_add_tail`, che internamente usano `__list_add`). Questa prende due parametri:
    1. Il puntatore al campo `list_head` dell'elemento da inserire (nel tuo caso `&pcb->p_list`);
    2. Il puntatore alla `list_head` della lista in cui inserire (la sentinella, es. `&ready_queue`);
- **Iterazione:** Partendo dalla sentinella (`head`), si usa il puntatore `next` per scorrere gli elementi. `head->next` ti darà un puntatore a `struct list_head`, **non** direttamente al `pcb_t`;
- **Accesso al dato (`container_of`):** Poiché scendendo nella lista hai solo puntatori a `struct list_head` (il campo `p_list`), per risalire al PCB che contiene quella lista devi usare la macro `container_of`.

```c
struct list_head *pos;
struct pcb_t *current_proc;
struct list_head ready_queue; /* Assumi sia già inizializzata e piena */

/* Iterazione manuale */
for (pos = ready_queue.next; pos != &ready_queue; pos = pos->next) {
    /* Recupero il PCB che contiene questo specifico 'pos' (che corrisponde a p_list) */
    current_proc = container_of(pos, struct pcb_t, p_list);
    
    /* Ora posso accedere ai campi del PCB */
    printf("PID: %d\n", current_proc->p_pid);
}

/* Spesso esiste una macro 'list_for_each' che fa il for automaticamente */
```

la logica è "generica" perché il PCB contiene diverse `list_head` per scopi diversi:

1. `struct list_head p_list;` -> Usata per la coda dei processi (es. Ready Queue);
2. `struct list_head p_child;` -> Usata per collegare i figli di questo processo (questo nodo sarà la "sentinella" per la lista dei suoi figli);
3. `struct list_head p_sib;` -> Usata per collegare questo processo nella lista dei figli del suo genitore (fratelli).

Quando usi `container_of`, devi specificare il membro corretto su cui stai iterando.
Esempio: se stai scorrendo la lista dei fratelli (`p_sib`), la macro sarà:
`container_of(ptr, struct pcb_t, p_sib)`.

### Dettagli Tecnici Specifici

**1. Distinzione tra Tipo e Membro**
Nel tuo appunto scrivi: *"usare next() (ottengo il p_list)"*.
Tecnicamente: usando `next` ottieni un puntatore di tipo `struct list_head *`. Questo puntatore punta esattamente al membro `p_list` che si trova dentro il `pcb_t` successivo.

**2. La macro `container_of`**
La macro serve a calcolare l'indirizzo di inizio della struttura `pcb_t` sottraendo l'offset del membro `p_list`.
La sintassi corretta è:
`container_of(ptr, type, member)`

Applicata al tuo codice:

- `ptr`: è il puntatore all'elemento corrente della lista (es. `pos`, di tipo `struct list_head*`);
- `type`: è il tipo della struttura contenitore (`struct pcb_t`);
- `member`: è il nome del campo nella struttura (`p_list`).

**3. Esempio di Codice (Iterazione)**

Supponiamo tu abbia una lista chiamata `ready_queue` e voglia stampare i PID di tutti i processi.
Ecco come appare il codice rispettando la tua richiesta di stile (senza parentesi graffe dove possibile):

fase 1 (livello 2): gestione delle code (che serviranno per la fase/livello successivo).

```c
/* process table entry type */
typedef struct pcb_t {
	/* process queue */
	struct list_head p_list;
	/* process tree fields */
	struct pcb_t *p_parent; /* ptr to parent */
	struct list_head p_child; /* children list */
	struct list_head p_sib; /* sibling list */
	/* process status information */
	state_t p_s; /* processor state */
	cpu_t p_time; /* cpu time used by proc */
	/* Pointer to the semaphore the process is currently blocked on */
	int *p_semAdd;
	/* Pointer to the support struct */
	support_t *p_supportStruct;
	/* Indicator of priority */
	int p_prio;
	/* process id */
	int p_pid;
} pcb_t, *pcb_PTR;
```

Siamo all’interno del kernel quindi non c’è allocazione dinamica ma solo statica. 

`*outChild(pcb_t *p)` termina un figlio, che per esempio ha generato un’eccezione, ma non sappiamo dov’è, va cercato all’interno della gerarchia e aggiustarla dopo averlo rimosso. parametro puntatore del figlio da rimuovere.

struttura che non c’è nel pdf: array che tiene i semafori attivi.

`bp()` permette di creare una chiamata di funzione in un punto qualsiasi di codice, permettendo, mettendo un breakpoint del debugger su `bp()` , di mettere un vero breakpoint in qualsiasi punto del codice e non solo all’inizio di una funzione.