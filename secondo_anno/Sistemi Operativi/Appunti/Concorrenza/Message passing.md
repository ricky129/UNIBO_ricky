
> [!NOTE] Obiettivo d'esame
> Nei compiti scritti del Prof. Davoli quando un esercizio richiede il paradigma del **Message Passing** bisogna attenersi rigorosamente a questo modello: **nessuna memoria condivisa**, nessun uso di primitive semaforiche/monitor o chiamate di fantasia (es. `block`, `wakeup`), e **nessun busy-waiting**.

---

# Natura del paradigma e definizioni fondamentali
- **Paradigma di comunicazione vs sincronizzazione**:
  - *Semafori e Monitor* sono paradigmi di sincronizzazione su memoria condivisa.
  - *Message passing* è un paradigma di **comunicazione** a **memoria privata**: la sincronizzazione avviene come effetto collaterale dello scambio dei dati.
- **Messaggio**: insieme strutturato di informazioni formattato dal processo mittente e interpretato dal processo destinatario.
- **Meccanismo di scambio**: il sistema operativo copia le informazioni del messaggio dallo spazio di indirizzamento del mittente a quello del destinatario (isolamento e protezione della memoria).
  - *Overhead*: comporta la copiatura fisica dei dati tra spazi di memoria distinti (minore efficienza rispetto alla memoria condivisa pura).

---

# Primitive di base e tassonomia

## Operazioni
- **`send`**: usata dal mittente per spedire un messaggio a un destinatario. Il destinatario deve essere **sempre specificato esplicitamente** (indirizzamento diretto).
- **`receive`**: usata dal destinatario per prelevare un messaggio. Il mittente può essere specificato (`pid`) oppure non specificato tramite la costante **`ANY`** (accetta da chiunque).

## Classificazione delle tipologie di Message Passing

| Tipologia                   | Primitiva `send` | Primitiva `receive` | Presenza Coda / Buffer             | Comportamento e Sincronizzazione                                                                                                                                                                                |
| :-------------------------- | :--------------- | :------------------ | :--------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **MP Sincrono**             | `ssend(m, dst)`  | `sreceive(snd)`     | **Assente** (capacità 0)           | **Rendez-vous**: mittente e destinatario devono incontrarsi simultaneamente. Il mittente si blocca finché il destinatario non riceve; il destinatario si blocca attendendo l'arrivo contestuale del mittente.   |
| **MP Asincrono**            | `asend(m, dst)`  | `areceive(snd)`     | **Presente**, coda/mailbox $\ge 1$ | **Disaccoppiato**: il mittente deposita il messaggio nella coda ed esce subito. Il destinatario legge immediatamente se ci sono messaggi accumulati, oppure si blocca se la coda è vuota (*receive bloccante*). |
| **MP Totalmente Asincrono** | `asend(m, dst)`  | `nb_receive(snd)`   | **Presente**, coda/mailbox $\ge 1$ | **Completamente disaccoppiato**: il mittente non si blocca. La `receive` **non è bloccante**: legge dalla coda se presente, altrimenti restituisce subito un valore *nullo* senza sospendersi.                  |

## Varianti in letteratura
- **Canali / Mailbox**: invio su un canale logico (`channel.send(m)`) anziché direttamente al PID.
- **Pattern Send-Receive-Reply**:
  - Il mittente non si sblocca alla semplice `receive`, ma solo quando il ricevente chiama esplicitamente `reply(ack, sender)`.
---

# Implementazioni incrociate e potere espressivo

## MP sincrono implementato tramite MP asincrono
È sufficiente un protocollo di handshake con messaggio **ACK** di riscontro:
```c
void ssend(msg_t msg, pid_t dst) {
    asend(<getpid(), msg>, dst);
    msg_t ack = areceive(dst);   // si blocca in attesa dell'ACK dal destinatario
}

msg_t sreceive(pid_t snd) {       // snd può essere ANY
    pid_t sender;
    msg_t msg;
    <sender, msg> = areceive(snd);
    asend(ACK, sender);          // sblocca il mittente con l'ACK
    return msg;
}
```

## MP asincrono implementato tramite MP sincrono
Poiché l'operazione `ssend` nativa blocca il mittente, per rendere l'invio asincrono è necessario introdurre un **server di smistamento (buffer)** con code private:
```c
/* Processo Server */
process server {
    int waiting[N][N] = 0;       // contatori processi in attesa su receive
    Queue queue[N][N];           // code messaggi per ogni coppia mittente/destinatario

    while (true) {
        msg_t msg = sreceive(ANY);
        
        if (msg == <SND, m, p, q>) {
            if (waiting[p][q] > 0) {
                ssend(m, q);     // consegna diretta al destinatario in attesa
                waiting[p][q]--;
            } else {
                queue[p][q].enqueue(m); // memorizza nel buffer
            }
        } else if (msg == <RCV, q, p>) {
            if (queue[p][q].isEmpty()) {
                waiting[p][q]++;
            } else {
                msg_t m = queue[p][q].dequeue();
                ssend(m, q);
            }
        }
    }
}

/* Chiamate di libreria per il processo chiamante */
void asend(msg_t m, pid_t dst) {
    ssend(<SND, m, getpid(), dst>, server);
}

msg_t areceive(pid_t snd) {
    ssend(<RCV, getpid(), snd>, server);
    return sreceive(server);
}
```

## Relazione formale di potere espressivo
- **Definizione di espressività ($A \ge B$)**: un paradigma $A$ è espressivo almeno quanto $B$ se è possibile scrivere una libreria che implementi le chiamate di $B$ mediante $A$ senza processi ausiliari.
- **Teorema di Davoli-Montresor**:
  - Tra i modelli a **memoria condivisa**: $\text{Semafori} \equiv \text{Semafori Binari} \equiv \text{Monitor}$ (stesso identico potere espressivo, convertibili reciprocamente a livello di libreria).
  - Tra i modelli a **memoria privata**:
    $$\text{MP Asincrono} > \text{MP Sincrono}$$
    Il Message Passing Asincrono ha **maggiore potere espressivo** di quello sincrono: implementare il sincrono con l'asincrono richiede una semplice libreria con ACK; implementare l'asincrono con il sincrono richiede obbligatoriamente un **processo attivo aggiuntivo** (server/buffer).

> [!example]- Caso d'esame: potere espressivo tra MP asincrono e sincrono — Appello 2018-09-19 (g.2c)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2018-09-19-testo.pdf|scritto-2018-09-19 (g.2c)]]
>
> **Testo:**
> Perché il servizio di message passing asincrono e quello sincrono non hanno lo stesso potere espressivo?
>
> **Soluzione:**
> Due servizi hanno lo stesso potere espressivo se ciascuno può essere implementato mediante l'altro tramite una sola libreria di funzioni, **senza introdurre processi ausiliari (server)**.
> - Dal message passing **asincrono** è possibile implementare quello **sincrono** con una semplice libreria client/server senza processi aggiuntivi: il mittente invia `<getpid(), msg>` con `asend` e attende l'ACK con `areceive(dst)`, mentre il ricevente invia `ACK` subito dopo la ricezione.
> - Viceversa, dal message passing **sincrono** non è possibile implementare quello **asincrono** senza processi server aggiuntivi: ogni `ssend` blocca il mittente fino all'avvenuta `sreceive` del destinatario, quindi in assenza di processi terzi che facciano da buffer nessun processo può inviare e proseguire immediatamente prima che il destinatario chiami la ricezione. Perciò $\text{MP Asincrono} > \text{MP Sincrono}$.

---

# Filosofi a cena con MP asincrono
Ogni bacchetta è gestita come un processo servitore con gestione atomica delle richieste:
```c
process Philo[i] {
    while (true) {
        think();
        // Ordine asimmetrico delle risorse per evitare deadlock circolare
        pid_t first  = chopstick[MIN(i, (i + 1) % 5)];
        pid_t second = chopstick[MAX(i, (i + 1) % 5)];

        asend(<PICKUP, i>, first);
        msg_t ack1 = areceive(first);

        asend(<PICKUP, i>, second);
        msg_t ack2 = areceive(second);

        eat();

        asend(<PUTDOWN, i>, first);
        asend(<PUTDOWN, i>, second);
    }
}

process chopstick[i] {
    boolean free = true;
    Queue queue;

    while (true) {
        msg_t msg = areceive(ANY);
        if (msg == <PICKUP, j>) {
            if (free) {
                free = false;
                asend(ACK, philo[j]);
            } else {
                queue.enqueue(j);
            }
        } else if (msg == <PUTDOWN, j>) {
            if (queue.isEmpty()) {
                free = true;
            } else {
                pid_t next = queue.dequeue();
                asend(ACK, philo[next]);
            }
        }
    }
}
```

# Produttore-consumatore con processo manager (MP sincrono)
```c
process Producer {
    while (true) {
        Object x = produce();
        ssend(x, PCmanager);
    }
}

process Consumer {
    while (true) {
        Object x = sreceive(PCmanager);
        consume(x);
    }
}

process PCmanager {
    while (true) {
        Object x = sreceive(Producer);
        ssend(x, Consumer);
    }
}
```

---

# Ennalogo per il message passing
1. **Nessun mescolamento di paradigmi**: negli esercizi di message passing è severamente vietato usare semafori, lock, variabili condivise o procedure entry di monitor.
2. **Nessun busy-waiting**: non implementare cicli di attesa attiva (`while(!received) { ... }`).
3. **Nessuna funzione inventata**: non usare primitive non definite (come `sleep`, `yield`, `check_message`, `wakeup`).
4. **Validità delle strutture dati**: è possibile definire code, mappe o buffer ausiliari purché non contengano logica magica o primitiva di sincronizzazione.

---

# Prove ed esercizi d'esame collegati
Archivio completo dei sorgenti in `Prove/` e delle tracce scritte PDF con relativi testi e soluzioni:

> [!example]- Caso d'esame: MP parzialmente sincrono (`pssend` / `psreceive`) — Appello 2019-02-14 (c.2)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2019-02-14/c2_pssend.c|2019-02-14/c2_pssend.c]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2019-02-14-testo.pdf|scritto-2019-02-14 (c.2)]]
>
> **Testo:**
> Sia dato un servizio di message passing asincrono. Senza fare uso di processi server implementare un servizio di message passing parzialmente sincrono (nel quale l'operazione `pssend` blocchi il chiamante fino ad avvenuta ricezione del messaggio e la operazione `psreceive` non sia bloccante, quindi deve ritornare immediatamente `"None"` se non è stato ricevuto alcun messaggio corrispondente alle richieste).
>
> **Soluzione:**
> Occorre distinguere i messaggi applicativi da quelli di riscontro (`ACK`) e usare il trucco del **messaggio sentinella** (`END` inviato a sé stessi) per sondare tutta la mailbox asincrona senza rimanere bloccati:
> ```c
> Queue<pair<pid_t, msg_t>> q;
>
> void pssend(msg_t msg, pid_t dest) {
>     asend(<DATA, getpid(), msg>, dest);
>     while (true) {
>         <tag, snd, val> = arecv(dest);
>         if (tag == ACK)
>             break;
>         q.enqueue(<snd, val>);
>     }
> }
>
> msg_t psreceive(pid_t snd) { // snd può essere ANY
>     if (q.has(snd)) {
>         <s, m> = q.dequeue(snd);
>         asend(<ACK, getpid(), NULL>, s);
>         return m;
>     }
>     asend(<END, getpid(), NULL>, getpid());
>     msg_t res = NONE;
>     bool found = false;
>     while (true) {
>         <tag, s, val> = arecv(ANY);
>         if (tag == END && s == getpid())
>             break;
>         if (tag == DATA) {
>             if (!found && (snd == ANY || s == snd)) {
>                 res = val;
>                 found = true;
>                 asend(<ACK, getpid(), NULL>, s);
>             } else {
>                 q.enqueue(<s, val>);
>             }
>         }
>     }
>     return res;
> }
> ```

> [!example]- Caso d'esame: MP asincrono con selezione di mittenti (`samp`) — Appello 2021-05-26 (c.2)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2021-05-26/c2_samp.c|2021-05-26/c2_samp.c]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2021-05-26-testo.pdf|scritto-2021-05-26 (c.2)]]
>
> **Testo:**
> Dato un servizio di message passing asincrono implementare un servizio di message passing asincrono a selezione di mittenti (`samp`) senza fare uso di processi server, con primitive `sasend(message, destination)` e `sarecv(senders)`, dove `senders` è un insieme e `sarecv` restituisce il primo messaggio spedito da uno dei processi in `senders` (o da qualsiasi processo se `senders` è vuoto).
>
> **Soluzione:**
> ```c
> Queue<pair<pid_t, msg_t>> buf;
>
> void sasend(msg_t message, pid_t destination) {
>     asend(<getpid(), message>, destination);
> }
>
> msg_t sarecv(set_of_pids senders) {
>     if (senders.isEmpty()) {
>         if (!buf.isEmpty())
>             return buf.dequeue().msg;
>         <snd, msg> = arecv(ANY);
>         return msg;
>     }
>     for (int i = 0; i < buf.len(); i++) {
>         if (buf.get(i).snd in senders)
>             return buf.extract(i).msg;
>     }
>     while (true) {
>         <snd, msg> = arecv(ANY);
>         if (snd in senders)
>             return msg;
>         buf.enqueue(<snd, msg>);
>     }
> }
> ```

> [!example]- Caso d'esame: MP sincrono a spedizione multipla (`mulsend` / `mulrecv`) — Appelli 2020-01-15 (c.2), 2020-02-20
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2020-01-15-testo.pdf|scritto-2020-01-15 (c.2)]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2020-02-20/c2_mulsend.c|2020-02-20/c2_mulsend.c]]
>
> **Testo:**
> Dato un servizio di message passing asincrono scrivere un servizio di message passing sincrono a spedizione multipla (senza fare uso di processi server) con `mulsend(pid_t destination, T msg, int times)` e `T mulrecv(pid_t sender)`. `mulsend` spedisce `msg` a `destination` `times` volte e termina solo quando `msg` è stato ricevuto `times` volte da `destination`. Il valore `0` in `mulrecv` indica ricezione da qualsiasi mittente (`ANY`).
>
> **Soluzione:**
> Ogni consegna effettua un handshake con `ACK` verso l'effettivo mittente `pid` estratto dal messaggio (e non verso `sender`, che potrebbe valere `0` / `ANY`):
> ```c
> void mulsend(pid_t destination, T msg, int times) {
>     while (times > 0) {
>         asend(<getpid(), msg>, destination);
>         arecv(destination); // attende ACK della singola ricezione
>         times--;
>     }
> }
>
> T mulrecv(pid_t sender) {
>     pid_t target = (sender == 0) ? ANY : sender;
>     <pid, msg> = arecv(target);
>     asend(ACK, pid);
>     return msg;
> }
> ```

> [!example]- Caso d'esame: MP sincrono concatenato (`chained_send` / `chained_recv`) — Appello 2021-09-15 (c.2)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2021-09-15/c2_chained.c|2021-09-15/c2_chained.c]]
>
> **Testo:**
> Dato un servizio di message passing sincrono scrivere, senza fare uso di processi server, un servizio di message passing sincrono concatenato con `chained_send(T msg, list_of_pids dests)` e `T chained_recv(void)`. Tutti i processi in `dests` devono ricevere `msg`; il mittente si sblocca quando il primo processo di `dests` chiama `chained_recv`, il primo si sblocca quando il secondo chiama `chained_recv` e così via.
>
> **Soluzione:**
> Si incapsulano il payload e la coda residua `dests` nello stesso pacchetto sincrono: ogni ricevente inoltra il pacchetto al destinatario successivo prima di restituire `payload`:
> ```c
> typedef struct { T payload; list_of_pids remaining_dests; } chained_packet;
>
> void chained_send(T msg, list_of_pids dests) {
>     if (dests.empty()) return;
>     chained_packet p = { msg, dests };
>     pid_t first = p.remaining_dests.pop_front();
>     ssend(p, first); // si blocca finché 'first' non chiama chained_recv
> }
>
> T chained_recv(void) {
>     chained_packet p = sreceive(ANY);
>     if (!p.remaining_dests.empty()) {
>         pid_t next = p.remaining_dests.pop_front();
>         ssend(p, next); // sblocca il precedente e si blocca fino a 'next'
>     }
>     return p.payload;
> }
> ```

> [!example]- Caso d'esame: MP sincrono standard da sincrono senza selezione del mittente (`sasend` / `sarecv`) — Appello 2022-01-17 (c.2)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2022-01-17/c2_sasend.c|2022-01-17/c2_sasend.c]]
>
> **Testo:**
> Un servizio di message passing sincrono senza selezione del mittente prevede `sasend(msg_t msg, pid dest)` e `msg_t sarecv(void)`. Implementare il servizio di message passing sincrono standard (`ssend` / `sreceive(pid_t snd)`) senza fare uso di processi server.
>
> **Soluzione:**
> ```c
> Queue<pair<pid_t, msg_t>> q;
>
> void ssend(msg_t msg, pid_t dest) {
>     sasend(<getpid(), msg>, dest);
> }
>
> msg_t sreceive(pid_t snd) {
>     if (snd == ANY && !q.isEmpty())
>         return q.dequeue().msg;
>     if (snd != ANY && q.has(snd))
>         return q.extract(snd).msg;
>     while (true) {
>         <s, m> = sarecv();
>         if (snd == ANY || s == snd)
>             return m;
>         q.enqueue(<s, m>);
>     }
> }
> ```
> *(Nota: per la semantica sincrona, `sasend` sblocca il mittente nel momento in cui il destinatario riceve con `sarecv()`, anche se il messaggio viene bufferizzato temporaneamente in `q` in attesa che venga selezionato quello specifico `snd`.)*

> [!example]- Caso d'esame: dispatcher multi-server client-server — Appello 2022-06-21 (c.2)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2022-06-21/c2_dispatcher.c|2022-06-21/c2_dispatcher.c]]
>
> **Testo:**
> Un servizio client-server con MP asincrono usa `N` server identici (`server[0..N-1]`) e un processo `dispatcher`: ogni client esegue `asend(<getpid(), request>, dispatcher); result = arecv(dispatcher);` e ogni server esegue `request = arecv(dispatcher); result = compute(request); asend(<getpid(), result>, dispatcher);`. Scrivere il processo `dispatcher`.
>
> **Soluzione:**
> Il dispatcher mantiene la coda dei client in attesa (`reqQueue`), la lista dei server liberi (`freeServers`) e la mappa `client_of[server_pid]` per instradare il risultato al client corretto:
> ```c
> void dispatcher() {
>     Queue<pid_t> freeServers; // inizializzata con server[0..N-1]
>     Queue<pair<pid_t, msg_t>> reqQueue;
>     map<pid_t, pid_t> client_of;
>
>     while (true) {
>         <snd, payload> = arecv(ANY);
>         if (snd not in server_pids) {
>             if (!freeServers.isEmpty()) {
>                 pid_t srv = freeServers.dequeue();
>                 client_of[srv] = snd;
>                 asend(payload, srv);
>             } else {
>                 reqQueue.enqueue(<snd, payload>);
>             }
>         } else {
>             pid_t cli = client_of[snd];
>             asend(payload, cli);
>             if (!reqQueue.isEmpty()) {
>                 <next_cli, next_req> = reqQueue.dequeue();
>                 client_of[snd] = next_cli;
>                 asend(next_req, snd);
>             } else {
>                 freeServers.enqueue(snd);
>             }
>         }
>     }
> }
> ```

> [!example]- Caso d'esame: message passing testardo (`tsend` / `trecv`) — Appello 2022-07-20 (c.2)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2022-07-20/c2_tsend.c|2022-07-20/c2_tsend.c]]
>
> **Testo:**
> Dato un servizio di message passing asincrono implementare un servizio di message passing testardo che consegna solo i messaggi ricevuti due volte con il medesimo contenuto da qualsiasi mittente (i due messaggi uguali possono provenire anche da mittenti diversi). Prevede `tsend(msg_t msg, pid_t dest)` e `msg_t trecv(void)`. Il message passing testardo ha lo stesso potere espressivo del message passing asincrono?
>
> **Soluzione:**
> ```c
> multiset<msg_t> seen;
>
> void tsend(msg_t msg, pid_t dest) {
>     asend(msg, dest);
>     asend(msg, dest);
> }
>
> msg_t trecv(void) {
>     while (true) {
>         msg_t m = arecv(ANY);
>         if (m in seen) {
>             seen.remove_one(m);
>             return m;
>         }
>         seen.add(m);
>     }
> }
> ```
> **Potere espressivo**: **sì**, ha lo stesso potere espressivo del message passing asincrono standard (senza selezione del mittente). Con MP asincrono lo si implementa tramite `tsend`/`trecv`; viceversa, con il servizio testardo si implementa MP asincrono senza processi server facendo eseguire `tsend(<getpid(), m>, dst)` e `trecv()` (oppure mantenendo una coda locale se serve anche filtrare sul mittente).

> [!example]- Caso d'esame: MP asincrono con contatore (`casend` / `carecv` / `cacount`) — Appello 2023-02-15 (c.2)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2023-02-15/c2_camess.c|2023-02-15/c2_camess.c]]
>
> **Testo:**
> Dato un servizio di MP asincrono implementare un servizio di MP asincrono con contatore avente `casend(pid_t dest, T msg)`, `T carecv(pid_t sender)` e `int cacount(pid_t sender)` (ritorna il numero di messaggi già in attesa dal mittente indicato). È possibile implementare un meccanismo di MP completamente asincrono dato il servizio con contatore?
>
> **Soluzione:**
> - **`casend` / `carecv` / `cacount`**: `casend` chiama `asend(<getpid(), msg>, dest)`. Per implementare `cacount(sender)` senza bloccarsi, si usa una funzione ausiliaria `drain()` basata sul messaggio sentinella `<getpid(), TAG>` inviato a sé stesso: `drain()` svuota tutti i messaggi attualmente arrivati nella mailbox di `arecv(ANY)` trasferendoli nella coda locale `db`. Così `cacount(sender)` esegue `drain()` e conta gli elementi di `db` provenienti da `sender` (o tutti se `ANY`). `carecv(sender)` restituisce da `db` se `cacount(sender) > 0`, altrimenti legge da `arecv(ANY)` fino al primo messaggio di `sender` accodando gli altri in `db`.
> - **MP completamente asincrono**: **sì**, basta scrivere:
>   ```c
>   T nb_recv(pid_t sender) {
>       if (cacount(sender) == 0)
>           return NULL;
>       return carecv(sender);
>   }
>   ```

> [!example]- Caso d'esame: MP asincrono a messaggi di lunghezza arbitraria su pacchetti da 256 B — Appello 2024-06-25 (c.2)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2024-06-25/c2_256b.c|2024-06-25/c2_256b.c]]
>
> **Testo:**
> Con un meccanismo di MP asincrono a dimensione massima 256 byte (`lasend(byte *msg, pid_t dest)`, `byte *larecv(pid_t sender)`, ordine FIFO per mittente, `sizeof(pid_t) == 4`), implementare senza processi server `asend(msg_t *msg, pid_t dest)` e `msg_t arecv(pid_t sender)` per messaggi di lunghezza arbitraria.
>
> **Soluzione:**
> Poiché i pacchetti di ciascun mittente arrivano in ordine FIFO ma possono provenire da mittenti diversi, ogni frammento da 256 byte include 4 byte iniziali di header (`pid_t` mittente + flag/indicatore di ultimo frammento o lunghezza residua, oppure 4 byte di `pid` + 1 byte `is_last` e 251 byte di dati). In `asend`, il messaggio viene suddiviso in blocchi da $\le 251$ byte inviando `lasend` sequenziali marcando l'ultimo blocco (`MORE` vs `LAST`). In `arecv(sender)`, il ricevente legge frammenti tramite `larecv(sender)` e accoda ciascun chunk nel buffer `pending[pkt.sender]` finché il frammento marcato `LAST` completa il messaggio del mittente richiesto (ricomponendolo in `msg_t`).

> [!example]- Caso d'esame: MP asincrono da servizio broadcast (`absend` / `abrecv`) — Appello 2025-01-15 (c.2)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2025-01-15/c2_brdcst.c|2025-01-15/c2_brdcst.c]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2017-07-17-testo.pdf|scritto-2017-07-17 (c.2)]]
>
> **Testo:**
> Sia dato un servizio di message passing asincrono broadcast con `void absend(msg_type msg)` (ricevuto da tutti i processi) e `msg_type abrecv(void)` (riceve i messaggi di ogni mittente in ordine FIFO). È possibile implementare senza processi server un servizio di message passing asincrono standard (`asend` / `arecv`)?
>
> **Soluzione:**
> **Sì.** Poiché ogni messaggio broadcast viene ricevuto da tutti i processi, ogni mittente incapsula mittente e destinatario nella tupla inviata e ogni ricevente scarta localmente i pacchetti non destinati a sé stesso, bufferizzando quelli destinati a sé provenienti da mittenti non ancora richiesti:
> ```c
> Queue<pair<pid_t, msg_t>> db;
>
> void asend(msg_t msg, pid_t dest) {
>     absend(<getpid(), dest, msg>);
> }
>
> msg_t arecv(pid_t sender) {
>     if (sender == ANY && !db.isEmpty())
>         return db.dequeue().msg;
>     if (sender != ANY && db.has(sender))
>         return db.extract(sender).msg;
>     while (true) {
>         <snd, dst, m> = abrecv();
>         if (dst == getpid()) {
>             if (sender == ANY || snd == sender)
>                 return m;
>             db.enqueue(<snd, m>);
>         }
>     }
> }
> ```

> [!example]- Caso d'esame: MP completamente asincrono a liste (`nbl_send` / `nbl_receive`) — Appello 2025-06-13 (c.2)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2025-06-13/c2_nbl.c|2025-06-13/c2_nbl.c]]
>
> **Testo:**
> Dato un servizio di message passing asincrono, costruire un servizio completamente asincrono a liste con `nbl_send(msg_t m, pid_t dest)` e `list of msg_t nbl_receive(pid_t sender)` che restituisce la lista di tutti i messaggi ricevuti da `sender` (o da tutti se `sender == -1`), oppure una lista vuota senza attendere se non ve ne sono.
>
> **Soluzione:**
> Per non bloccarsi mai quando non ci sono messaggi in attesa, `nbl_receive` invia un messaggio sentinella a sé stesso, svuota tutta la coda di sistema in `q` finché non rilegge la propria sentinella, ed estrae da `q` tutti i messaggi corrispondenti a `sender`:
> ```c
> Queue<pair<pid_t, msg_t>> q;
>
> void nbl_send(msg_t m, pid_t dest) {
>     asend(<DATA, getpid(), m>, dest);
> }
>
> list_of_msg nbl_receive(pid_t sender) {
>     asend(<END, getpid(), NULL>, getpid());
>     while (true) {
>         <tag, snd, msg> = arecv(ANY);
>         if (tag == END && snd == getpid())
>             break;
>         q.enqueue(<snd, msg>);
>     }
>     if (sender == -1)
>         return q.dequeue_all_msgs();
>     return q.extract_all_msgs_from(sender);
> }
> ```

> [!example]- Caso d'esame: analisi di programmi client-server MP (`dilemma` e `call4fun`) — Appelli 2019-07-15 (c.2), 2020-02-20 (c.2)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2019-07-15-testo.pdf|scritto-2019-07-15 (c.2)]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2020-02-20-testo.pdf|scritto-2020-02-20 (c.2)]]
>
> **Testo:**
> - *2019-07-15 (c.2)*: Data `fun dilemma(x) { asend((getpid(), x, ""), serverproc); return arecv(serverproc); }` e `serverproc` che cicla con `(pid, x, y) = arecv(None); if x == "": asend(y, pid); else asend((pid, x[1:], y + x[0]), getpid())`, cosa calcola `dilemma`? Se più processi chiamano `dilemma` in concorrenza il calcolo avviene in modo corretto? Perché?
> - *2020-02-20 (c.2)*: Data `call4fun(x) { asend(server, (getpid(), x, 0, 1)); return arecv(server); }` e `server` che cicla con `(s, n, r, v) = arecv(*); if (n > 0) asend(server, (s, n-1, r+v, v+2)); else asend(s, r)`, cosa calcola `call4fun` e come viene calcolato questo valore?
>
> **Soluzione:**
> - **`dilemma(x)` (`2019-07-15 c.2`)**:
>   - Ad ogni passo sposta il primo carattere `x[0]` in coda all'accumulatore `y` (`y + x[0]`). Quindi `dilemma(x)` calcola semplicemente la **funzione identità** (restituisce una copia identica della stringa `x`).
>   - **In concorrenza funziona in modo CORRETTO**: `serverproc` non conserva alcuno stato globale/condiviso tra una richiesta e la successiva; l'intero stato `(pid, x, y)` viaggia dentro ogni singolo messaggio verso sé stesso, quindi anche se i messaggi di client diversi si intercalano nella coda di `serverproc`, ciascuna tupla porta con sé il `pid` originario e al termine viene recapitata esattamente al client richiedente (che filtra `arecv(serverproc)`).
> - **`call4fun(x)` (`2020-02-20 c.2`)**:
>   - Inizializza `r = 0, v = 1` e ripete `n = x` passi ricorsivi tramite messaggi del server a sé stesso, sommando in `r` il valore dispari `v` e incrementando ogni volta `v` di `2`:
>     $$r = \sum_{k=0}^{x-1} (2k + 1) = 1 + 3 + 5 + \dots + (2x - 1) = x^2$$
>   - Pertanto `call4fun(x)` calcola il **quadrato $x^2$** (per $x \ge 0$; per $x \le 0$ restituisce $0$). Funziona correttamente anche in concorrenza per lo stesso motivo (stato privato nel messaggio).

> [!example]- Caso d'esame: servizio "distratto" con ufficio smarriti (`dms`) — Appello 2017-05-29 (c.2)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2017-05-29-testo.pdf|scritto-2017-05-29 (c.2)]]
>
> **Testo:**
> Dato un MP asincrono "distratto" (`dmsgend(pid_t dest, msg_t msg)` che talvolta dimentica la destinazione e consegna al processo impostato con `dset_lost_n_found(pid_t pid)`, e `msg_t dmsgrecv()` senza selezione del mittente), implementare usando un processo ufficio messaggi smarriti un servizio di MP asincrono standard senza selezione del mittente (`amsgsend` / `amsgrecv`).
>
> **Soluzione:**
> `amsgsend` include l'identità del destinatario `dest` nel messaggio inviato con `dmsgend`. Il processo `ufficio_smarriti` si registra con `dset_lost_n_found(getpid())`, legge di continuo i messaggi smarriti con `dmsgrecv()` e li rispedisce al vero destinatario:
> ```c
> process ufficio_smarriti {
>     dset_lost_n_found(getpid());
>     while (true) {
>         <dest, msg> = dmsgrecv();
>         dmsgend(dest, <dest, msg>);
>     }
> }
>
> void amsgsend(pid_t dest, msg_t msg) {
>     dmsgend(dest, <dest, msg>);
> }
>
> msg_t amsgrecv(void) {
>     <dest, msg> = dmsgrecv();
>     return msg;
> }
> ```

> [!example]- Caso d'esame: coordinamento fra N server di stampa senza processi aggiuntivi — Appello 2018-02-12 (c.2)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2018-02-12-testo.pdf|scritto-2018-02-12 (c.2)]]
>
> **Testo:**
> Con MP asincrono, i client inviano messaggi stringa a caso a uno di `N` server (`server[0], ..., server[N-1]`). Scrivere il codice dei server affinché ciascuno stampi i messaggi ricevuti, ma se un client invia lo stesso messaggio (allo stesso server o a due server diversi) esso risulti stampato **una sola volta** da uno solo dei server che l'hanno ricevuto, senza aggiungere ulteriori processi.
>
> **Soluzione:**
> Senza processi extra, `server[0]` funge da coordinatore per il registro globale `printed` senza mai bloccarsi in attesa di altri server (prevenendo ogni ciclo di deadlock):
> ```c
> set<string> printed; // mantenuto solo da server[0]
>
> process server[i] { // i = 0..N-1
>     while (true) {
>         msg = arecv(ANY);
>         if (msg == <CHECK, s, sender_srv>) { // gestito solo da server[0]
>             bool ok = (s not in printed);
>             if (ok) printed.add(s);
>             asend(ok, sender_srv);
>         } else { // stringa s da un client
>             if (i == 0) {
>                 if (s not in printed) {
>                     printed.add(s);
>                     print(s);
>                 }
>             } else {
>                 asend(<CHECK, msg, getpid()>, server[0]);
>                 if (arecv(server[0]) == true)
>                     print(msg);
>             }
>         }
>     }
> }
> ```

> [!example]- Caso d'esame: serializzazione di stampe distribuite su `proc['a'..'z']` — Appello 2018-05-28 (c.2)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2018-05-28-testo.pdf|scritto-2018-05-28 (c.2)]]
>
> **Testo:**
> Ventisei processi `proc['a']..proc['z']` stampano ciascuno solo la propria lettera inoltrando il resto della stringa al carattere successivo; i client inviano `asend(proc[s[0]], (None, s))`. Se due client inviano `"ciao"` e `"mondo"` in concorrenza, l'output si mischia (`"cmionadoo"`). Correggere i server senza aggiungere processi né modificare i client affinché ogni stringa sia stampata interamente prima della successiva.
>
> **Soluzione:**
> Si designa `proc['a']` come **arbitro/scheduler** delle stampe (usando sempre `arecv(ANY)` e una coda locale `pending`, senza attese bloccanti su altri server):
> ```c
> process proc[x] { // x = 'a'..'z'
>     bool busy = false; // usato solo da proc['a']
>     Queue<string> pending;
>     while (true) {
>         <tag, string s> = arecv(ANY);
>         if (tag == None) { // richiesta da un client
>             asend(<REQ, s>, proc['a']);
>         } else if (tag == REQ && x == 'a') {
>             if (!busy) {
>                 busy = true;
>                 asend(<GO, s>, proc[s[0]]);
>             } else {
>                 pending.enqueue(s);
>             }
>         } else if (tag == DONE && x == 'a') {
>             if (pending.isEmpty()) busy = false;
>             else asend(<GO, pending.dequeue()>, proc[pending_head[0]]);
>         } else if (tag == GO) {
>             print(x);
>             if (len(s) > 1) asend(<GO, s[1:]>, proc[s[1]]);
>             else asend(<DONE, "">, proc['a']);
>         }
>     }
> }
> ```
> *(In alternativa più compatta: se `x == 'a'` e riceve `REQ`, quando `!busy` avvia `GO` su `proc[s[0]]`; per evitare la lettura `pending_head[0]` dopo il dequeue, basta fare `next_s = pending.dequeue(); asend(<GO, next_s>, proc[next_s[0]]);`.)*

> [!example]- Caso d'esame: MP sincrono LIFO da MP asincrono — Appello 2018-09-19 (c.2)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2018-09-19-testo.pdf|scritto-2018-09-19 (c.2)]]
>
> **Testo:**
> Dato un servizio di message passing asincrono, implementare un nuovo servizio di message passing sincrono e LIFO. Il ricevente deve svuotare la coda dei messaggi in attesa di essere ricevuti e consegnare al chiamante l'ultimo messaggio arrivato non prima però di aver inviato un messaggio di conferma per sbloccare il mittente. Nessun messaggio deve essere perduto.
>
> **Soluzione:**
> ```c
> Stack<pair<pid_t, msg_t>> stk;
>
> void lsend(msg_t m, pid_t dst) {
>     asend(<DATA, getpid(), m>, dst);
>     arecv(dst); // attende l'ACK di avvenuta consegna
> }
>
> msg_t lrecv(void) {
>     asend(<END, getpid(), NULL>, getpid());
>     while (true) {
>         <tag, snd, msg> = arecv(ANY);
>         if (tag == END && snd == getpid())
>             break;
>         stk.push(<snd, msg>);
>     }
>     if (stk.isEmpty()) {
>         <tag, snd, msg> = arecv(ANY); // nessuno in coda: attende il primo arrivo
>         stk.push(<snd, msg>);
>     }
>     <snd, msg> = stk.pop(); // estrae l'ultimo arrivato (LIFO)
>     asend(ACK, snd);        // sblocca il solo mittente del messaggio consegnato
>     return msg;
> }
> ```

> [!example]- Caso d'esame: MP sincrono a ricezione multipla (`ms_send` / `ms_recv`) e deadlock — Appello 2019-01-15 (c.2)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2019-01-15-testo.pdf|scritto-2019-01-15 (c.2)]]
>
> **Testo:**
> Dato un MP asincrono senza processi server:
> - *a)* implementare `ms_send(pid dest, msg_t msg)` e `ms_recv(int n, pid *senders, msg_t *msgs)` che attende `n` messaggi provenienti dai mittenti in `senders` (ciascuno può essere `ANY`) mettendoli in `msgs`. I mittenti degli `n` messaggi devono rimanere in attesa fino al completamento della `ms_recv`.
> - *b)* analizzare i casi di deadlock possibili.
>
> **Soluzione:**
> - **a) Implementazione**:
>   ```c
>   void ms_send(pid_t dest, msg_t msg) {
>       asend(<getpid(), msg>, dest);
>       arecv(dest); // rimane bloccato fino al termine di tutta la ms_recv
>   }
>
>   void ms_recv(int n, pid_t *senders, msg_t *msgs) {
>       pid_t actual[n];
>       for (int i = 0; i < n; i++) {
>           <snd, m> = arecv(senders[i]);
>           actual[i] = snd;
>           msgs[i] = m;
>       }
>       // Sblocca tutti gli n mittenti solo quando tutti gli n messaggi sono stati raccolti
>       for (int i = 0; i < n; i++)
>           asend(ACK, actual[i]);
>   }
>   ```
> - **b) Analisi dei deadlock**:
>   1. **Duplicati nello stesso vettore `senders`**: se uno stesso processo `P` compare più volte in `senders` (o se `senders[0] == ANY` consuma l'unico messaggio di `P` richiesto in `senders[1] == P`), `P` rimane bloccato nella prima `ms_send` senza poter eseguire la seconda, bloccando per sempre la `ms_recv`.
>   2. **Attese circolari / incrociate**: se due o più processi invocano `ms_recv` attendendo ciascuno messaggi che l'altro invierebbe solo dopo la propria `ms_recv`, o se un mittente bloccato nella `ms_send` deve prima sbloccarsi per inviare un messaggio a uno degli altri `n` mittenti ancora attesi dalla stessa `ms_recv`.

---

# Domande e note correlate
- [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/Domande/domande_concorrenza.md|Domande di teoria sulla programmazione concorrente]]
- *(Nota: il file [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2025-02-11/c2_potereespress.c|2025-02-11/c2_potereespress.c]] riguarda il confronto di potere espressivo tra semafori ennari e ordinari ed è collegato in [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Appunti/Concorrenza/Programmazione concorrente/Semafori|Semafori]].)*
