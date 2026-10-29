# Semafori

## Descrizione informale
Un semaforo è una variabile intera non negativa che gestisce l'accesso a risorse condivise. Le due operazioni fondamentali sono:
- **P (wait)**: attende che il valore del semaforo sia positivo e lo decrementa.
- **V (signal)**: incrementa il valore del semaforo.

Entrambe le operazioni sono **atomiche**, garantendo che non vi siano interferenze tra processi concorrenti.

## Invariante del semaforo
Siano:
- `n_p` il numero di operazioni **P** completate,
- `n_v` il numero di operazioni **V** completate,
- `init` il valore iniziale del semaforo.

Allora vale l'invariante:

$$n_p \le n_v + \text{init}$$

Il valore corrente del semaforo è quindi:

$$\text{valore} = n_v + \text{init} - n_p \ge 0$$

## Casi d'uso
| Tipo | `init` | Significato |
|------|--------|------------|
| **Eventi** | `0` | Il semaforo conta eventi; il valore non può superare il numero di eventi prodotti. |
| **Risorse** | `>0` | Il semaforo conta risorse disponibili; il valore indica quante risorse sono libere.

## Implementazione pratica
### Sistema monoprocessore
- È possibile **disabilitare** gli interrupt all'inizio dell'operazione **P/V** e riabilitarli alla fine, evitando interruzioni critiche.
- La sezione critica è breve, quindi il tempo di disabilitazione è limitato.

### Sistema multiprocessore
- Non è pratico disabilitare gli interrupt; si usano **spin‑lock** o primitive del kernel per garantire l'atomicità.

> **Nota**: queste tecniche riducono il busy‑waiting ma non lo eliminano completamente nelle sezioni critiche di **P** e **V**.

![Diagramma semaforo](![[Pasted image 20261028160511.png]])

## Semafori binari
Un semaforo binario è una variante in cui il valore può essere solo `0` o `1`.
- Serve a garantire **mutua esclusione** (simile a un mutex).
- Ha lo stesso potere espressivo dei semafori generali.

### Invariante
$$0 \le n_v + \text{init} - n_p \le 1$$

### Implementazione in C
```c
void P() {
    mutex.P();
    if (value > 0) {
        value--;
        mutex.V();
    } else {
        BinarySemaphore *S = new BinarySemaphore(0);
        queue.enqueue(S);
        mutex.V();
        S->P();
        free(S);
    }
}
```

---

## Riferimenti teorici e considerazioni d'esame

### Natura e responsabilità del programmatore
- **Costrutto di basso livello**: la gestione della sincronizzazione e della mutua esclusione è interamente affidata al programmatore, che deve invocare correttamente e simmetricamente le coppie di `P()` e `V()`. Un errore o un'inversione nell'ordine delle chiamate genera deadlock, livelock o violazioni della mutua esclusione.
- **Confronto con busy waiting**: costrutti basati su pura attesa attiva (Dekker, Peterson, spinlock su Test&Set) non hanno il potere espressivo dei semafori con code bloccanti nel kernel o nel runtime.
- **Differenza tra deadlock e livelock**:
  - *Deadlock*: due o più processi si bloccano a vicenda in attesa circolare di risorse e rimangono bloccati a tempo indeterminato.
  - *Livelock*: i processi continuano a cambiare stato attivo o a scambiarsi la risorsa senza compiere progresso utile, consumando CPU.

### Tecnica dello Split Binary Semaphore e passaggio del testimone
Nelle sincronizzazioni avanzate a semafori (come nel metodo di Andrews per guardie ed espressioni `<await(B) -> S>`):
- Un insieme di semafori binari (un semaforo per ciascuna condizione di attesa più un eventuale `mutex` di ingresso) soddisfa la proprietà che **al massimo uno solo** tra essi assume valore `1` in qualsiasi istante:
  $$\sum \text{sem}_i + \text{mutex} \le 1$$
- Quando un processo attivo modifica lo stato e risveglia un processo in attesa su `sem[i]`, esegue `sem[i].V()` **senza** rilasciare prima il `mutex`: il diritto di mutua esclusione viene trasferito direttamente (*passaggio del testimone*), prevenendo interferenze da parte di processi appena arrivati. Se nessuna condizione è soddisfatta, viene eseguita `mutex.V()`.
