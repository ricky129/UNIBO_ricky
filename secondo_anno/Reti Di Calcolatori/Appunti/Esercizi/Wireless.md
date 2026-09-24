[[UNIBO_ricky/secondo_anno/Reti Di Calcolatori/Appunti/Reti di calcolatori|← Reti di Calcolatori]]

Ecco il **formulario definitivo per l'esercizio sulle Trasmissioni Wireless (Link Budget e Antenne)**.

Analizzando tutti i compiti (incluse le immagini WhatsApp e gli appelli più recenti), questo esercizio è un puro problema di bilancio matematico. Per superarlo devi padroneggiare le conversioni e applicare una singola formula base, ma devi stare molto attento ai "trabocchetti" sulle distanze e sulle antenne.

Ecco la tua "cassetta degli attrezzi" per risolverlo in pochi minuti.

---

### 🧱 1. LE CONVERSIONI SALVAVITA (Da scrivere subito sul foglio)

Nelle formule del wireless, **non puoi mai sommare o sottrarre i milliwatt (mW) con i decibel (dB o dBm)**. Devi sempre convertire la potenza iniziale da `mW` a `dBm`.

Non serve la calcolatrice scientifica, il prof usa valori che si calcolano a mente con queste **4 regole fisse**:

- **Punto di partenza:** $1 \text{ mW} = \mathbf{0 \text{ dBm}}$
- **Se moltiplichi per 10 i mW** $\rightarrow$ Aggiungi **+10 dBm**
- **Se dividi per 10 i mW** $\rightarrow$ Sottrai **10 dBm**
- **Se moltiplichi per 2 i mW** $\rightarrow$ Aggiungi **+3 dBm**
- **Se dividi per 2 i mW** $\rightarrow$ Sottrai **3 dBm**

**Esempi pratici dai compiti passati:**

- *Testo dà 20 mW:* $20 \text{ mW} = 1 \text{ mW} \times 10 \times 2 \rightarrow 0 \text{ dBm} + 10 + 3 = \mathbf{13 \text{ dBm}}$
- *Testo dà 40 mW:* $40 \text{ mW} = 1 \text{ mW} \times 10 \times 2 \times 2 \rightarrow 0 \text{ dBm} + 10 + 3 + 3 = \mathbf{16 \text{ dBm}}$
- *Testo dà 25 mW:* $25 \text{ mW} = (1 \text{ mW} \times 100) / 4 \rightarrow 0 \text{ dBm} + 20 - 3 - 3 = \mathbf{14 \text{ dBm}}$

---

### 🧮 2. L'EQUAZIONE FONDAMENTALE (Il Link Budget)

Tutto l'esercizio ruota attorno a questa disequazione. Scrivila in cima alla pagina:

**$P_{rx} = P_{tx} + G_{tx} + G_{rx} - \text{Loss}$**

- **$P_{rx}$:** Potenza Ricevuta (quella che arriva a destinazione, in `dBm`).
- **$P_{tx}$:** Potenza Trasmessa (IRPO), **convertita in `dBm`!**
- **$G_{tx}$ e $G_{rx}$:** Guadagno delle antenne trasmittente e ricevente (in `dBi`). Se il testo dice "antenna isotropica", il guadagno è $0$.
- **Loss (Decadimento):** L'attenuazione del segnale data dal testo (es. $110 \text{ dB}$). Va sempre *sottratta*.

**La Condizione di Sopravvivenza (Fade Margin):**
Affinché la comunicazione avvenga, la potenza ricevuta ($P_{rx}$) deve essere maggiore o uguale alla sensibilità del ricevitore (Receiver Sensitivity, $RS$) sommata all'eventuale margine di sicurezza.
**$P_{rx} \ge RS + \text{Fade Margin}$***(Nota: Spesso il testo dice esplicitamente "Considerare Fade Operating Margin pari a zero", in quel caso basta che $P_{rx} \ge RS$)*.

---

### 🧩 3. LE 3 VARIANTI DELL'ESERCIZIO

### VARIANTE A: "Quale bitrate si riesce a sostenere?"

*Ti vengono dati tutti i parametri e una tabella con i Receiver Sensitivity.*

1. Converti $P_{tx}$ in dBm.
2. Calcola $P_{rx} = P_{tx} + G_{tx} + G_{rx} - Loss$.
3. Guarda la tabella fornita: trova il valore di $RS$ più basso (cioè il numero negativo più grande, es. -87) che sia ancora *minore o uguale* al tuo $P_{rx}$.
4. Leggi il bitrate affianco a quel valore di $RS$.

### VARIANTE B: "Quale guadagno devono avere le antenne?"

*Ti viene dato il bitrate bersaglio (da cui leggi la $RS$ in tabella) e devi trovare il guadagno.*

1. Converti $P_{tx}$ in dBm.
2. Dalla tabella, estrai la $RS$ necessaria per il bitrate richiesto (es. per 40 Mbps serve $RS = -86 \text{ dBm}$).
3. Imposta l'equazione: $P_{tx} + G_{totale} - Loss \ge RS$.
4. Risolvi per trovare $G_{totale}$.
⚠️ **TRABOCCHETTO FREQUENTE:** Il testo spesso dice "se si usano due antenne **identiche**". Se l'equazione ti dice che serve un $G_{totale}$ di $8 \text{ dB}$, non rispondere 8! Dividi per 2: il guadagno della singola antenna sarà **$4 \text{ dBi}$**.

### VARIANTE C: "E se la distanza raddoppia / si dimezza?" (La Regola dei 6 dB)

*C'è sempre una domanda su cosa succede cambiando la distanza.*

- **La regola:** La propagazione nello spazio libero segue la *Regola dei 6 dB*.
- Se la distanza **raddoppia** ($\times 2$) $\rightarrow$ Il segnale perde **$-6 \text{ dB}$**.
- Se la distanza **quadruplica** ($\times 4$) $\rightarrow$ Il segnale perde **$-12 \text{ dB}$** (perché raddoppia due volte).
- Se la distanza **si dimezza** ($\div 2$) $\rightarrow$ Il segnale guadagna **$+6 \text{ dB}$**.
- *Come rispondere:* Prendi il tuo $P_{rx}$ calcolato in precedenza, applica il malus/bonus dei 6 dB, e guarda di nuovo la tabella per vedere se il nuovo valore "regge" ancora il bitrate.

---

### 👽 4. I "Casi Rari" (Fresnel e Rimbalzi)

Negli appelli del 2022 il professore ha inserito due domande teorico/pratiche particolari. Se ti capitano, ecco come risolverle:

**A) Il calcolo della Zona di Fresnel:***Domanda: A quanto ammonta il 100% del raggio della zona di Fresnel in metri?*

- **Formula:** $R_{100%} = 72.2 \times \sqrt{\frac{D}{4 \times F}}$
- $D$ è la distanza obbligatoriamente in **Miglia** (se te la dà in Km dividi per 1.609).
- $F$ è la frequenza obbligatoriamente in **GHz**.
- Il risultato che ottieni è in **Feet (Piedi)**. Moltiplicalo per `0.305` per convertirlo nella risposta finale in **Metri**.

**B) Interferenza e Rimbalzo (Anticipo o Ritardo di fase):***Domanda: Un segnale fa un percorso dritto di $X$ metri. Una copia del segnale fa un percorso a rimbalzo (es. muro) per un totale di $Y$ metri. Arriva in anticipo o in ritardo? Si annullano?*

1. **Risposta 1 fissa:** Arriva *sempre* in **ritardo di fase**, perché il percorso a rimbalzo è fisicamente più lungo della "Line of Sight" diretta.
2. **Calcolo Annullamento:**
    - Calcola la differenza in metri tra i due percorsi (es. percorso lungo 41m - percorso dritto 29m = differenza 12m).
    - Calcola la lunghezza d'onda ($\lambda$) del segnale: **$\lambda = \frac{300.000.000 \text{ m/s}}{\text{Frequenza in Hz}}$**.
    - Dividi la differenza in metri per $\lambda$.
    - *Risultato:* Se ottieni un numero intero (es. 1.0, 2.0), i segnali arrivano in fase (si sommano). Se ottieni un numero con la virgola ".5" (es. 1.5, 2.5), **i segnali arrivano in perfetta opposizione di fase e si annullano distruggendo la comunicazione**. In questo caso, aumentare la potenza non serve a nulla, perché aumenteresti proporzionalmente anche il segnale distruttivo!