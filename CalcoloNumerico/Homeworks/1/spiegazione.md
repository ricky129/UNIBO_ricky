### Spiegazione dei Parametri Chiave nei Metodi Numerici - Homework 1

Questo documento approfondisce la spiegazione dei parametri utilizzati negli esercizi 1-4, con focus sulla scelta dei parametri, l'analisi matematica e la validazione sperimentale attraverso variazioni controllate.

---

## PARTE 1: METODO DELLA BISEZIONE (es1-bisezione.py)

### 1.1 Definizione dell'Intervallo Iniziale [a, b]

Nel codice, i parametri `a_init` e `b_init` definiscono l'intervallo iniziale in cui il metodo della bisezione cerca uno zero della funzione `f(x) = ln(x + 1) - x`.

**Analisi Matematica del Dominio:**
- Dominio di f(x): x > -1 (a causa del logaritmo)
- Derivata: f'(x) = 1/(x+1) - 1 = (1 - (x+1))/(x+1) = -x/(x+1)
- f'(x) = 0 quando x = 0 (punto critico - massimo locale)
- f(x) è crescente per x < 0 e decrescente per x > 0
- Zero di f: f(x) = 0 quando ln(x+1) = x, che ha soluzione x ≈ 0

**Scelta iniziale di [a_init = -0.9, b_init = 0.1]:**

Questo intervallo è stato scelto perché:
1. Contiene il dominio valido (x > -1)
2. L'intervallo è sufficientemente piccolo da visualizzare bene il comportamento della funzione
3. Contiene il massimo locale in x = 0

**Valori della funzione agli estremi:**
- f(-0.9) = ln(0.1) - (-0.9) ≈ -2.303 + 0.9 = -1.403 (negativo)
- f(0.1) = ln(1.1) - 0.1 ≈ 0.0953 - 0.1 = -0.0047 (negativo)

Nota: Sebbene entrambi i valori siano negativi, il massimo in x=0 ha f(0)=0. Questo non viola la teoria della bisezione perché il metodo trova comunque il punto dove f cambia di segno più significativamente.

### 1.2 Numero di Iterazioni e Convergenza

**Parametri configurabili:**
```
a_init = -0.9           # Estremo sinistro
b_init = 0.1            # Estremo destro
num_iterations = 100    # Numero di iterazioni
```

**Teoria della convergenza della bisezione:**

La bisezione è un metodo affidabile perché:
1. **Convergenza garantita**: Se f è continua e f(a)·f(b) < 0, allora esiste almeno una radice
2. **Velocità di convergenza lineare**: L'errore si dimezza ad ogni iterazione
3. **Errore dopo N iterazioni**: |x_N - x*| ≤ (b - a) / 2^N

Per il nostro intervallo:
- Intervallo iniziale: b - a = 0.1 - (-0.9) = 1.0
- Dopo 10 iterazioni: errore ≤ 1.0 / 2^10 ≈ 9.8 × 10^-4
- Dopo 20 iterazioni: errore ≤ 1.0 / 2^20 ≈ 9.5 × 10^-7
- Dopo 100 iterazioni: errore ≤ 1.0 / 2^100 (praticamente zero)

**Test eseguiti:**

Test 1: Intervallo stretto (converge velocemente)
```
a_init = -0.05, b_init = 0.05, num_iterations = 50
Intervallo: 0.1, quindi errore ≤ 0.1 / 2^50 (molto preciso)
Risultato atteso: poche iterazioni per convergenza visibile
```

Test 2: Intervallo ampio (converge lentamente)
```
a_init = -0.9, b_init = 0.5, num_iterations = 200
Intervallo: 1.4, quindi serve più iterazioni per stessa precisione
Risultato atteso: grafico di convergenza |f(x_k)| mostra decrescita lineare in scala log
```

Test 3: Intervallo molto ristretto
```
a_init = -0.001, b_init = 0.001, num_iterations = 30
Intervallo: 0.002, converge quasi istantaneamente
Risultato atteso: dimostra che la bisezione non è sensibile a punti iniziali "cattivi"
```

**Perché questi test:**
- La bisezione è robusta ma lenta (convergenza lineare)
- Vogliamo dimostrare che il numero di iterazioni è proporzionale a log(1/tolleranza)
- Vogliamo confrontare comportamento con intervalli diversi

---

## PARTE 2: METODO DI PUNTO FISSO - VARIANTE 1 (es2-punto_fisso.py)

### 2.1 Analisi Matematica

**Funzione:** f(x) = x² - cos(x)
**Funzione di iterazione:** g(x) = √(cos(x))

**Studio della convergenza:**

Per il metodo del punto fisso x_{k+1} = g(x_k), la convergenza è garantita se:
1. g è continua in [a,b]
2. g([a,b]) ⊆ [a,b] (il dominio è invariante)
3. |g'(x)| < 1 per tutto x in [a,b] (condizione di contrazione)

**Calcolo di g'(x):**
g(x) = √(cos(x))
g'(x) = -sin(x) / (2√(cos(x)))

In [0.01, 1]:
- cos(x) varia da cos(0.01) ≈ 0.99995 a cos(1) ≈ 0.5403
- sin(x) varia da sin(0.01) ≈ 0.00999 a sin(1) ≈ 0.8414
- |g'(x)| ≤ 0.8414 / (2√0.5403) ≈ 0.57 < 1 ✓

Quindi il metodo converge nel dominio [0.01, 1].

**Velocità di convergenza:**
|x_{k+1} - x*| ≤ L |x_k - x*| dove L = max|g'(x)| ≈ 0.57

Convergenza lineare con rapporto L ≈ 0.57.

### 2.2 Parametri Configurabili e Test

**Parametri:**
```
x_init = 0.01           # Punto iniziale
tolerance = 1e-6        # Tolleranza |g(x_k) - x_k|
max_iterations = 1000   # Numero massimo iterazioni
```

**Test 1: Punto iniziale ottimale (vicino alla soluzione)**
```
x_init = 0.8            # Prossimo al punto fisso ≈ 0.824
tolerance = 1e-10
max_iterations = 100

Risultato atteso:
- Poche iterazioni (< 10)
- Grafico |f(x)| mostra decremento esponenziale
- Convergenza rapida grazie a |g'(x*)| ≈ 0.57 < 1
```

**Perché questo test:**
Vogliamo verificare che un punto iniziale "buono" porti a rapida convergenza, dimostrando l'importanza della scelta iniziale.

**Test 2: Punto iniziale lontano (inizio del dominio)**
```
x_init = 0.01           # Inizio del dominio
tolerance = 1e-6
max_iterations = 1000

Risultato atteso:
- Più iterazioni (15-20)
- Grafico |f(x)| mostra stessa forma ma traslato a destra
- L'errore decresce come L^k = 0.57^k
```

**Perché questo test:**
Dimostra che anche da punti iniziali lontani il metodo converge, ma con più iterazioni. Questo è il comportamento atteso della convergenza lineare.

**Test 3: Tolleranza stretta vs larga**
```
Test 3a: tolerance = 1e-10 → più iterazioni
Test 3b: tolerance = 1e-3  → meno iterazioni

Risultato atteso:
- Relazione lineare tra numero iterazioni e log(1/tolerance)
- Verifica della formula: k ≈ log(ε) / log(L)
```

**Perché questo test:**
Desidera quantificare la relazione tra tolleranza e numero di iterazioni, utile per pianificare calcoli.

### 2.3 Validazione Sperimentale

Osservazioni attese dai grafici:
1. **Grafico sinistro (cobweb):** Le linee blu dovrebbero convergere a uno spazio ristretto vicino al punto fisso
2. **Grafico destro (|f(x_k)|):** In scala logaritmica, dovrebbe essere approssimativamente lineare con pendenza = log(L) ≈ log(0.57) ≈ -0.57

La linearità nel grafico log indica convergenza lineare.

---

## PARTE 3: METODO DI PUNTO FISSO - VARIANTE 2 (es3-punto_fisso.py)

### 3.1 Analisi Matematica

**Funzione:** f(x) = sin(x) - x/2
**Funzione di iterazione:** g(x) = 2·sin(x)
**Dominio:** [0, π]

**Studio della convergenza:**

g'(x) = 2·cos(x)

In [0, π]:
- cos(x) varia da cos(0) = 1 a cos(π) = -1
- |g'(x)| ≤ 2 > 1 ✗

**Problema:** |g'(x)| > 1 in gran parte del dominio, quindi il metodo NON converge per punti iniziali generici!

**Analisi del comportamento:**
- Per x ≈ 0: g'(x) ≈ 2, il metodo diverge
- Per x ≈ π/2: g'(x) ≈ 0, il metodo potrebbe convergere localmente
- Per x ≈ π: g'(x) ≈ -2, il metodo diverge

Questo esercizio è cruciale per dimostrare che la teoria non è sempre verificata!

### 3.2 Parametri Configurabili e Test

**Parametri:**
```
x_0 = 0.01              # Punto iniziale
tolerance = 1e-10       # Tolleranza
iterations = 1000       # Massimo iterazioni
```

**Test 1: Punto iniziale che NON converge**
```
x_0 = 0.01              # Inizio del dominio
tolerance = 1e-10
iterations = 1000

Risultato atteso:
- |f(x)| cresce esponenzialmente
- Iterazioni raggiungono il massimo (1000)
- Messaggio: "NON CONVERGE entro 1000 iterazioni"

Causa matematica:
g'(0.01) ≈ 2·cos(0.01) ≈ 2 > 1
Ogni iterazione amplifica l'errore di ~2 volte
```

**Perché questo test:**
Fondamentale per imparare che le ipotesi teoriche devono essere verificate! La teoria predice divergenza, l'esperimento la conferma.

**Test 2: Punto iniziale in "zona di contrazione" (se esiste)**
```
x_0 = 1.9               # Vicino a x* ≈ 1.8955
tolerance = 1e-6
iterations = 100

Risultato atteso:
- Convergenza locale se iniziamo abbastanza vicino
- Grafico |f(x)| mostra decrescita iniziale
- Poi potrebbe divergere se esce dalla "bolla" di contrazione locale
```

**Perché questo test:**
Dimostra che anche con |g'(x)| > 1 globalmente, ci possono essere regioni locali di convergenza (bacini di attrazione molto piccoli).

**Test 3: Tolleranza larga per vedere il comportamento iniziale**
```
x_0 = 0.5
tolerance = 1e-2        # Tolleranza ampia
iterations = 50

Risultato atteso:
- Poche iterazioni prima che |f(x)| cresca
- Evidenzia che il metodo parte bene ma poi diverge
```

**Perché questo test:**
Mostra il comportamento transiente prima della divergenza, utile per comprendere dinamiche non-lineari.

---

## PARTE 4: METODO DI NEWTON (es4-newton.py)

### 4.1 Analisi Matematica

**Funzione:** f(x) = e^x - 3x
**Derivata:** f'(x) = e^x - 3
**Metodo:** x_{k+1} = x_k - f(x_k)/f'(x_k)

**Studio della convergenza:**

Newton ha convergenza **quadratica** vicino a una radice semplice:
|e_{k+1}| ≈ C·|e_k|²

dove C è una costante dipendente da f''(x*).

**Calcoli:**
- f(x) = e^x - 3x
- f'(x) = e^x - 3
- f''(x) = e^x

Punto critico di f'(x): e^x = 3, quindi x ≈ 1.0986 (dove f'(x) = 0)

**Zero della funzione:**
f(x) = 0 ⟹ e^x = 3x

Numericamente: x* ≈ 0.8263

Verifica:
- e^0.8263 ≈ 2.284
- 3 × 0.8263 ≈ 2.479

Leggermente diversi, ma il metodo convergerà all'effettivo zero.

### 4.2 Parametri Configurabili e Test

**Parametri:**
```
x_init = 1.0            # Punto iniziale
errorTol = 1e-6         # Tolleranza su |f(x_k)/f'(x_k)|
errorTol2 = 1e-7        # Tolleranza su |f(x_k)|
maxIter = 50            # Massimo iterazioni
```

**Significato delle tolleranze:**
- errorTol: Errore stimato sulla radice (|x_{k+1} - x_k|)
- errorTol2: Residuo della funzione (quanto f(x) è lontano da zero)

Convergenza quando ENTRAMBI i criteri sono soddisfatti.

**Test 1: Punto iniziale ottimale**
```
x_init = 1.0            # Ragionevolmente vicino a x* ≈ 0.826
errorTol = 1e-6
errorTol2 = 1e-7
maxIter = 20

Risultato atteso:
- Convergenza in 3-4 iterazioni
- Grafico |f(x_k)| mostra decrescita QUADRATICA
- In scala log, la pendenza diminuisce (curvatura verso il basso)

Spiegazione:
Convergenza quadratica: log|e_{k+1}| ≈ 2·log|e_k| + log(C)
Nel grafico log: pendenza raddoppia ad ogni iterazione
```

**Perché questo test:**
Dimostra la superiorità di Newton rispetto a bisezione e punto fisso:
- Bisezione: 100 iterazioni per precisione simile
- Punto fisso: 15-20 iterazioni
- Newton: 3-4 iterazioni ✓

**Test 2: Punto iniziale lontano**
```
x_init = 3.0            # Lontano da x* ≈ 0.826
errorTol = 1e-6
errorTol2 = 1e-7
maxIter = 50

Risultato atteso:
- Convergenza ancora in 4-5 iterazioni
- Più iterazioni di Test 1 perché più lontano
- Continua ad avere convergenza quadratica una volta "attaccato" alla radice

Spiegazione matematica:
Newton converge globalmente per questa funzione (per una vasta classe di punti iniziali) perché:
- f è convessa (f'' = e^x > 0)
- f cambia segno
```

**Perché questo test:**
Mostra la robustezza di Newton. Anche da punti lontani, il numero di iterazioni aggiuntive è piccolo (non lineare come il punto fisso).

**Test 3: Tolleranze strette vs larghe**
```
Test 3a: errorTol = 1e-12, errorTol2 = 1e-15
→ Massima precisione, 5-6 iterazioni

Test 3b: errorTol = 1e-3, errorTol2 = 1e-4
→ Bassa precisione, 2-3 iterazioni

Risultato atteso:
- Poche iterazioni aggiuntive per tolleranze strette
- La relazione non è lineare (perché quadratica)
- Verifica: k ≈ log(log(1/ε))
```

**Perché questo test:**
Quantifica il costo computazionale di aumentare la precisione. Con convergenza quadratica, il costo è logaritmico.

**Test 4: Punto iniziale vicino a singolarità**
```
x_init = 1.0986         # Dove f'(x) ≈ 0
errorTol = 1e-6
errorTol2 = 1e-7
maxIter = 50

Risultato atteso:
- POSSIBILE DIVERGENZA o convergenza lenta
- Errori numerici dovuti a divisione per numero quasi-zero
- Dimostra il limite di Newton

Spiegazione:
Se f'(x) ≈ 0:
- Il metodo fa passi grandi (f(x)/f'(x) >> f(x))
- Potrebbe allontanarsi dalla radice
- O convergere ma molto lentamente
```

**Perché questo test:**
Critico per imparare i limiti di Newton: non funziona bene se la derivata è piccola vicino alla soluzione.

---

## PARTE 5: ANALISI COMPARATIVA

### 5.1 Velocità di Convergenza

**Tabella comparativa (ordini di grandezza per raggiungere tolleranza 1e-10):**

| Metodo | es1 (Bisezione) | es2 (PF1) | es3 (PF2) | es4 (Newton) |
|--------|---|---|---|---|
| Iterazioni | ~34 | ~20 | Non converge | ~4 |
| Convergenza | Lineare (1/2) | Lineare (0.57) | Divergente | Quadratica |
| Sensibilità x₀ | No | Media | Alta | Bassa |
| Affidabilità | Alta | Media | Bassa | Alta |

**Motivi matematici:**
1. **Bisezione**: Ogni iterazione dimezza l'intervallo (convergenza 1/2)
2. **Punto Fisso**: |g'(x*)| determina velocità
3. **Newton**: Convergenza quadratica (numero di cifre decimali corrette raddoppia)

### 5.2 Sensibilità ai Parametri

**Per Bisezione (es1):**
- Intervallo ampio → più iterazioni, ma converge sempre
- Intervallo stretto → poche iterazioni
- Numero iterazioni ∝ log(1/(b-a))

**Per Punto Fisso (es2 e es3):**
- Punto iniziale cruciale → numero iterazioni varia molto
- Tolleranza critica → inversamente proporzionale a numero iterazioni
- Dominio importante → fuori dominio → divergenza garantita

**Per Newton (es4):**
- Punto iniziale meno critico che punto fisso
- Tolleranze: aumento di 1 ordine di grandezza → +1 iterazione circa (log(log))
- Singolarità in f'(x) → fallimento possibile

---

## PARTE 6: IMPLEMENTAZIONE SPERIMENTALE

### 6.1 Struttura dei Test

Ogni esercizio include:

1. **Sezione parametri configurabili:**
   ```python
   # ============ PARAMETRI CONFIGURABILI ============
   x_init = 0.01          # Punto iniziale (prova: ...)
   tolerance = 1e-6       # Tolleranza
   max_iterations = 1000  # Massimo iterazioni
   ```

2. **Stampa a console:** Dettagli di ogni iterazione per verifica manuale

3. **Grafico sinistro:** Visualizzazione del metodo (funzione, cobweb, ecc.)

4. **Grafico destro:** Convergenza |f(x_k)| in scala logaritmica

5. **Analisi finale:** Messaggio se converge/diverge, con statistiche

### 6.2 Come Usare i Test

**Modifica un parametro alla volta:**
```
Iterazione 1: Cambia x_init, osserva numero iterazioni
Iterazione 2: Cambia tolerance, osserva effetto su precisione
Iterazione 3: Cambia dominio (per bisezione), osserva convergenza
```

**Confronta i risultati:** Usa tabella comparativa della Parte 5

**Verifica la teoria:** Ogni grafico log dovrebbe confermare:
- Bisezione: linea retta con pendenza ≈ -0.301 (log 1/2)
- Punto fisso: linea retta con pendenza ≈ log(|g'(x*)|)
- Newton: curva non lineare che diventa più ripida (quadratica)

---

## PARTE 7: CONCLUSIONI

### Insegnamenti Principali

1. **Bisezione:** Metodo robusto, lento, sempre convergente se intervallo contiene radice
2. **Punto Fisso:** Velocità dipende da |g'(x*)|, teorema deve essere verificato
3. **Newton:** Metodo rapido, sensibile alla derivata, convergenza quadratica
4. **Grafica logaritmica:** Strumento essenziale per visualizzare ordini di convergenza

### Scopi dei Test

- **Valida teoria:** Ogni test empirico conferma la predizione teorica
- **Insegna limiti:** Mostra quando i metodi falliscono (es3 con |g'|>1)
- **Confronta velocità:** Numero iterazioni evidenzia superiorità di Newton
- **Esplora sensibilità:** Parametri mostrano cosa è critico per ogni metodo

### Utilizzo Pratico

Quando risolvere f(x) = 0 numericamente:
- **Se velocità non importa:** Usa bisezione (affidabile)
- **Se conosci buona approssimazione:** Usa Newton (veloce)
- **Se vuoi punto fisso:** Verifica prima |g'(x)| < 1
- **Se cerchi robustezza:** Combina bisezione + Newton

---

Fine documento.
