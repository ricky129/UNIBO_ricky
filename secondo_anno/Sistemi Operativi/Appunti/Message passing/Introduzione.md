# Operazioni di comunicazione tra processi

## `send`
- Utilizzata dal processo mittente per *spedire* un messaggio a un processo destinatario.
- Il processo destinatario deve essere specificato.

## `receive`
- Utilizzata dal processo destinatario per *ricevere* un messaggio dal mittente.
- Il mittente può essere specificato oppure può essere qualsiasi (`ANY`).

---

## Messaggi Passanti (Message Passing) – Modalità

### 1. Sincrono
- **Send sincrono**: il mittente resta bloccato finché il destinatario non riceve il messaggio.
- **Receive bloccante**: il destinatario resta in attesa finché il mittente non invia il messaggio.

**Sintassi**
```c
void ssend(msg_t m, pid_t dst);   // send sincrono
msg_t sreceive(pid_t snd);        // receive bloccante
```
- Se `snd` è `ANY`, il ricevitore accetta il messaggio da qualsiasi mittente.

### 2. Asincrono (parziale)
- **Send asincrono**: il mittente non attende la ricezione.
- **Receive bloccante**: il destinatario resta in attesa.

**Sintassi**
```c
void asend(msg_t m, pid_t dst);   // send asincrono
msg_t areceive(pid_t snd);        // receive bloccante
```

### 3. Completamente Asincrono
- **Send asincrono** (come sopra).
- **Receive non bloccante**: il destinatario ottiene immediatamente un valore “nullo” se non c’è alcun messaggio.

**Sintassi**
```c
void asend(msg_t m, pid_t dst);      // send asincrono
msg_t nb_receive(pid_t snd);         // receive non bloccante
```
- Se non c’è messaggio disponibile, la chiamata restituisce un messaggio *nullo*.

---

## Esempi di codice correlati
Di seguito sono riportati alcuni file di esempio presenti nel repository, utili per sperimentare le varie modalità di `send`/`receive`.

- [`c2_pssend.c`](file:///home/ricky/Documents/Obsidian%20Vault/UNIBO_ricky/secondo_anno/Sistemi%20Operativi/concorrenza/prove2/2019-02-14/c2_pssend.c) – implementazione di *pseudo‑send* sincrono (`pssend`).
- [`c2_sasend.c`](file:///home/ricky/Documents/Obsidian%20Vault/UNIBO_ricky/secondo_anno/Sistemi%20Operativi/concorrenza/prove2/2022-01-17/c2_sasend.c) – esempio di *send* asincrono (`sasend`).
- [`c2_chained.c`](file:///home/ricky/Documents/Obsidian%20Vault/UNIBO_ricky/secondo_anno/Sistemi%20Operativi/concorrenza/prove2/2021-09-15/c2_chained.c) – catena di `ssend` per più destinatari.
- [`c2_tsend.c`](file:///home/ricky/Documents/Obsidian%20Vault/UNIBO_ricky/secondo_anno/Sistemi%20Operativi/concorrenza/prove2/2022-07-20/c2_tsend.c) – *timed send* con timeout.

> **Nota**: i file sono disponibili nella cartella `concorrenza/prove2`. Puoi aprirli direttamente da Obsidian con i link sopra.

---

*(Fine della rielaborazione. Il contenuto è stato riformattato secondo le linee guida di `reformat-notes`.)*