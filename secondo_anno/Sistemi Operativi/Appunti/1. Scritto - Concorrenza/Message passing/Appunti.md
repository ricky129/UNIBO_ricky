
> [!NOTE] Obiettivo d'esame
> Nei compiti scritti del Prof. Davoli quando un esercizio richiede il paradigma del **Message Passing** bisogna attenersi rigorosamente a questo modello: **nessuna memoria condivisa**, nessun uso di primitive semaforiche/monitor o chiamate di fantasia (es. `block`, `wakeup`), e **nessun busy-waiting**.

---

# Natura del Paradigma e Definizioni Fondamentali
- **Paradigma di comunicazione vs sincronizzazione**:
  - *Semafori e Monitor* sono paradigmi di sincronizzazione su memoria condivisa.
  - *Message Passing* è un paradigma di **comunicazione** a **memoria privata**: la sincronizzazione avviene come effetto collaterale dello scambio dei dati.
- **Messaggio**: insieme strutturato di informazioni formattato dal processo mittente e interpretato dal processo destinatario.
- **Meccanismo di scambio**: il sistema operativo copia le informazioni del messaggio dallo spazio di indirizzamento del mittente a quello del destinatario (isolamento e protezione della memoria).
  - *Overhead*: comporta la copiatura fisica dei dati tra spazi di memoria distinti (minore efficienza rispetto alla memoria condivisa pura).

---

# Primitive di Base e Tassonomia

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

# Implementazioni Incrociate e Potere Espressivo

## MP Sincrono implementato tramite MP Asincrono
È sufficiente un protocollo di handshake con messaggio di riscontro (**ACK**):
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

## MP Asincrono implementato tramite MP Sincrono
Poiché l'operazione `ssend` nativa blocca il mittente, per rendere l'invio asincrono è necessario introdurre un processo ausiliario un **server di smistamento (buffer)** con code private:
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

---

# Risoluzione di Problemi Classici con Message Passing

## Filosofi a Cena (con Processi Chopstick e MP Asincrono)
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

## Produttore-Consumatore con Processo Manager (MP Sincrono)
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

# Ennalogo per il Message Passing
1. **Nessun mescolamento di paradigmi**: negli esercizi di message passing è severamente vietato usare semafori, lock, variabili condivise o procedure entry di monitor.
2. **Nessun busy-waiting**: non implementare cicli di attesa attiva (`while(!received) { ... }`).
3. **Nessuna funzione inventata**: non usare primitive non definite (come `sleep`, `yield`, `check_message`, `wakeup`).
4. **Validità delle strutture dati**: è possibile definire code, mappe o buffer ausiliari purché non contengano logica magica o primitiva di sincronizzazione.

---

# Prove ed Esercizi d'Esame Collegati
Nei temi d'esame in [`Appunti/1. Scritto - Concorrenza/prove`](file:///home/ricky/Documents/Obsidian%20Vault/UNIBO_ricky/secondo_anno/Sistemi%20Operativi/Appunti/1.%20Scritto%20-%20Concorrenza/prove) trovi le tipiche tracce di Message Passing risolte:
- [`c2_pssend.c`](file:///home/ricky/Documents/Obsidian%20Vault/UNIBO_ricky/secondo_anno/Sistemi%20Operativi/Appunti/1.%20Scritto%20-%20Concorrenza/prove/2019-02-14/c2_pssend.c): Implementazione di *pseudo-send* sincrono senza processi server.
- [`c2_sasend.c`](file:///home/ricky/Documents/Obsidian%20Vault/UNIBO_ricky/secondo_anno/Sistemi%20Operativi/Appunti/1.%20Scritto%20-%20Concorrenza/prove/2022-01-17/c2_sasend.c): Servizio di *send* asincrono avanzato.
- [`c2_chained.c`](file:///home/ricky/Documents/Obsidian%20Vault/UNIBO_ricky/secondo_anno/Sistemi%20Operativi/Appunti/1.%20Scritto%20-%20Concorrenza/prove/2021-09-15/c2_chained.c): Catena sequenziale di messaggi per broadcast sincrono.
- [`c2_tsend.c`](file:///home/ricky/Documents/Obsidian%20Vault/UNIBO_ricky/secondo_anno/Sistemi%20Operativi/Appunti/1.%20Scritto%20-%20Concorrenza/prove/2022-07-20/c2_tsend.c): Primitive con scadenza e gestione del timeout (*timed send*).
- [`c2_potereespress.c`](file:///home/ricky/Documents/Obsidian%20Vault/UNIBO_ricky/secondo_anno/Sistemi%20Operativi/Appunti/1.%20Scritto%20-%20Concorrenza/prove/2025-02-11/c2_potereespress.c): Quesito d'esame formale sulla gerarchia di potere espressivo tra paradigmi.
