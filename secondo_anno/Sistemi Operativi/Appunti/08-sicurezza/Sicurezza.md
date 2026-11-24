[[Indice|← Sistemi Operativi]]

# Sicurezza e Controllo degli Accessi nei Sistemi Operativi

> [!NOTE] Obiettivo didattico e d'esame
> Comprendere i principi di autenticazione e autorizzazione nel SO, la protezione delle password con funzioni One-Way e salt, le matrici degli accessi (confronto ACL vs Capability e problema della revoca) e i meccanismi di cifratura simmetrica a blocchi (Feistel Cipher / DES).

---

## 1. Crittografia Simmetrica: La Funzione DES (Data Encryption Standard)

Nelle architetture di sicurezza e nei richiami di rete/sistemi, il DES rappresenta il paradigma per eccellenza dei cifrari a blocchi basati su rete di Feistel.

### Proprietà e Struttura
- Il DES è un algoritmo simmetrico a blocchi (blocco di testo in chiaro da 64 bit, chiave effettiva da 56 bit con 8 bit di parità).
- Sfrutta una **One-Way Function (OWF)** all'interno di una **Rete di Feistel**: il vantaggio straordinario dell'architettura di Feistel è che consente di effettuare sia la crittografia che la decifratura usando esattamente lo stesso circuito o logica di calcolo, invertendo unicamente l'ordine di applicazione delle sotto-chiavi.

### Meccanica dei Round di Feistel
Il blocco di input a ogni round $i$ viene diviso in due metà uguali di 32 bit: parte sinistra ($L$) e parte destra ($R$).

Per ogni round $i = 1 \dots 16$:
$$
\begin{aligned}
L_i &= R_{i-1} \\
R_i &= L_{i-1} \oplus \text{OWF}(K_i, R_{i-1})
\end{aligned}
$$
dove $\oplus$ indica l'operazione di **XOR**.

### Proprietà di Inversione (Decifratura)
Poiché l'operazione di XOR gode della proprietà che $A \oplus B \oplus B = A$:
$$
L_{i-1} = R_i \oplus \text{OWF}(K_i, L_i) \quad \text{e} \quad R_{i-1} = L_i
$$
Questo processo viene ripetuto per **16 round** per ottenere il testo cifrato $L_{16}$ e $R_{16}$ (o per decifrare il testo cifrato nel messaggio originale).

*(Vedi approfondimento in: [[UNIBO_ricky/secondo_anno/Reti Di Calcolatori/Appunti/Sicurezza#Data Encryption Standard|Data Encryption Standard in Reti di Calcolatori]])*

## Funzione RSA
- vengono scelti due numeri primi molto grandi **p** e **q** (almeno 100 cifre)
    
    
- si chiami **n=pq**.
    
    
- si sceglie un valore **d** in modo tale che sia primo con **(p-1)(q-1)**
    
    
        
        
- sia **e** l'inverso moltiplicativo di **d mod (p-1)(q-1)**
    
    
    - cioé: **de mod (p-1)(q-1)=1**
        
        
- allora
    
    
    - **E(m) = C = mᵉ mod n**
        
        
    - **D(C) = m = Cᵈ mod n**
        

---
# Vulnerabilità
## Buffer overflow
Fornire ad un programma un insieme di dati di dimensioni superiori a quella prevista. Nel migliore dei casi il programma crasha con un segmentation fault. Nei casi peggiori è possibile che l'attaccante prenda il controllo della macchina. 
## 2. Autenticazione e Gestione delle Password: Il Ruolo del "Salt"

Nei moderni sistemi operativi (incluso Unix/Linux con `/etc/shadow`), le credenziali degli utenti non vengono mai memorizzate in chiaro.

### Funzioni Hash One-Way
- La password inserita dall'utente viene passata a una funzione crittografica a una via (es. SHA-512, bcrypt, yescrypt): $\text{hash} = H(\text{password})$.
- All'autenticazione, il SO calcola l'hash della password digitata e lo confronta con il valore memorizzato.

### Perché il Sale (Salt) è Indispensabile?
Un attacco banale a una tabella di sole password hash consiste nell'uso di dizionari precalcolati e **Rainbow Tables** (tabelle giganti che associano a milioni di hash le rispettive password comuni). Inoltre, due utenti con la stessa password avrebbero lo stesso hash nel database.

Il sistema operativo risolve il problema introducendo una stringa casuale detta **Salt (Sale)**:
$$
\text{Memorizzato nel file shadow} = \text{salt} + H(\text{salt} \mathbin{\Vert} \text{password})
$$

> [!example] Domanda d'Esame: Dimensione del Salt (Appello 2024-05-29)
> **D**: *Perché un solo byte per il sale non sarebbe sufficiente?*
> **R**: Un sale di un solo byte può assumere al massimo $2^8 = 256$ valori possibili. Con così poche combinazioni, un attaccante potrebbe calcolare un numero ridottissimo di tabelle precalcolate (256 tabelle invece di una sola), rendendo il costo computazionale dell'attacco a dizionario ancora estremamente accessibile. Un sale robusto (almeno 64 o 128 bit casuali) rende la precomputazione computazionalmente impossibile.

---

## 3. Matrice degli Accessi: ACL vs Capability

La protezione delle risorse (file, periferiche, aree di memoria) rispetto ai soggetti (utenti o processi) viene modellata formalmente tramite la **Matrice degli Accessi**, in cui le righe rappresentano i soggetti e le colonne gli oggetti.

Poiché la matrice è quasi interamente sparsa, i sistemi operativi reali la implementano per righe o per colonne:

```
                  Oggetto 1 (File A)       Oggetto 2 (File B)
Soggetto 1 (Alice)      Read, Write                 Read
Soggetto 2 (Bob)            Read                     -
```

### Access Control List (ACL) — Orientata agli Oggetti (Colonne)
- Ad ogni risorsa viene associata una lista esplicita di soggetti con i relativi diritti permessi:
  - Es: File A $\to$ `[Alice: RW, Bob: R]`.
- Modello classico adottato nei file system Unix/POSIX e Windows NTFS.

### Capability List — Orientata ai Soggetti (Righe)
- A ciascun soggetto o processo viene associato un insieme di "biglietti" o "titoli di credito" infalsificabili (le **Capability**), che concedono al possessore il diritto di accedere a determinati oggetti.
- Il processo presenta la capability al sistema per accedere alla risorsa.

### Confronto Critico: La Revoca dei Diritti (Revocation)
Uno dei temi d'esame centrali del Prof. Davoli riguarda la complessità comparata nella **revoca di un diritto**:

| Modello | Complessità di Revoca | Meccanismo Operativo |
| :--- | :--- | :--- |
| **ACL** | **Immediata e Semplice** | Basta accedere all'oggetto e cancellare o modificare la riga corrispondente all'utente nella sua ACL. Tutti gli accessi successivi saranno istantaneamente revocati. |
| **Capability** | **Complessa e Dispendiosa** | Poiché le capability sono distribuite in possesso ai soggetti (e possono essere state duplicate o trasmesse a processi figli), ritirarle richiede meccanismi complessi: scansione globale della memoria di tutti i processi, tabelle di indirection con puntatori revocabili, timestamp di scadenza obbligatori, o rigenerazione crittografica delle chiavi. |

---

## 4. Modello di Protezione Unix Standard e Bit Speciali

Nei sistemi Unix, il controllo accessi standard sui file adotta un modello DAC (*Discretionary Access Control*) compatto:
- Tre classi di utenti: **Owner (u)**, **Group (g)**, **Others (o)**.
- Tre permessi per ciascuna classe: **Read (r - 4)**, **Write (w - 2)**, **Execute (x - 1)**.

### Bit Speciali: SUID, SGID e Sticky Bit
- **SUID (Set User ID - ottale 4000)**:
  - Quando un file binario eseguibile ha il bit SUID attivo, chiunque lo esegua assume durante l'esecuzione i privilegi del **proprietario del file** (es. `root`) anziché quelli dell'utente chiamante.
  - Esempio classico: il comando `/usr/bin/passwd`, che consente a un utente normale di modificare temporaneamente il file protetto `/etc/shadow`.
- **SGID (Set Group ID - ottale 2000)**:
  - Su file binari: esecuzione con i privilegi del gruppo del file.
  - Su directory: qualsiasi nuovo file creato all'interno eredita automaticamente il gruppo della directory anziché il gruppo primario dell'utente creatore.
- **Sticky Bit (ottale 1000)**:
  - Applicato a directory condivise (es. `/tmp`): impedisce agli utenti di cancellare o rinominare i file altrui, anche se la directory ha permessi di scrittura globali (`777`). Un file può essere rimosso solo dal suo proprietario o da `root`.
