[Assiomi](Assiomi.md)

[Differenza tra prova intuizionista e classica](Differenza%20tra%20prova%20intuizionista%20e%20classica.md)

[Ricorsione strutturale](Ricorsione%20strutturale.md)

[Metodologia delle Dimostrazioni Formali](Metodologia%20delle%20Dimostrazioni%20Formali.md)

# **Deduzione naturale per la logica proposizionale**

Ti verrà presentato un ragionamento, spesso formulato in linguaggio naturale (ad esempio una frase con "Se... allora...", "Quando...", ecc.), che dovrai formalizzare. Il tuo compito sarà quello di **verificare la correttezza del ragionamento costruendo un albero di deduzione naturale**. È quasi sempre specificato di preferire una prova intuizionista rispetto a una classica, ove possibile.

# **Teoria assiomatica degli insiemi**

Dovrai svolgere una dimostrazione logica (valida nel prim'ordine) per verificare una determinata proprietà o relazione tra insiemi. In questo tipo di esercizio è fondamentale **esplicitare l'enunciato di tutti gli assiomi di teoria degli insiemi che utilizzi** (come l'assioma dell'intersezione, dell'unione o di separazione) prima e durante i passaggi della dimostrazione. Fai molta attenzione in questo esercizio a non confondere le regole di introduzione ed eliminazione per i quantificatori o a non postulare insiemi inesistenti.

# **Implementazione di funzioni per ricorsione strutturale**

In questo esercizio viene richiesto di implementare una funzione che opera su strutture dati (come liste di numeri, liste prive di duplicati, relazioni o stringhe RLE) **utilizzando esclusivamente la ricorsione strutturale** (vedi esempi in [[Ricorsione strutturale]]). Generalmente, dovrai anche definire delle funzioni ausiliarie; le regole richiedono di commentare ogni funzione ausiliaria specificando **cosa fa** (il suo scopo) e non come lo fa a livello di codice.

# **Dimostrazioni per induzione strutturale**

Dovrai dimostrare formalmente un teorema o una proprietà matematica riguardante funzioni o strutture dati (liste, [[Alberi Binari|alberi binari]], ecc.) procedendo per **induzione strutturale**. L'esercizio richiede la stesura rigorosa della dimostrazione, indicando chiaramente i casi base, l'ipotesi induttiva e i passaggi logico-matematici che portano all'uguaglianza o alla tesi. A volte potrebbe esserti richiesto di enunciare e dimostrare prima un *lemma ausiliario* utile alla prova finale.

# **Deduzione naturale al prim'ordine**

L'ultimo scoglio è la logica del prim'ordine pura: riceverai un enunciato logico simbolico contenente quantificatori universali $\forall$ ed esistenziali $\exists$. Dovrai applicare le **regole della deduzione naturale per i quantificatori**, partendo dalle ipotesi per arrivare alla tesi, sempre provando prima a trovare una prova intuizionista se fattibile.

*(Nota: a seconda dell'appello, l'esercizio di programmazione ricorsiva e quello di induzione potrebbero essere uniti sotto uno stesso blocco e un altro argomento esploso su due esercizi, ma le 5 competenze testate rimangono sempre esattamente le stesse).*

# Ricorsione
*(Esercitazioni e codice sorgente Lean: [[primo_anno/Logica/Lean/ricorsione/101225.lean|101225.lean]] e [[primo_anno/Logica/Lean/ricorsione/171225.lean|171225.lean]])*

## Caso del prodotto

Nel tipo di dato algebrico dei numeri naturali, **`S m`** rappresenta il "successore di `m`". Come suggeriscono le note del codice, per capire le funzioni aritmetiche **è molto utile pensare a `S m` concettualmente come se fosse** $1 + m$.

Se applichiamo questa intuizione al caso ricorsivo, l'algoritmo sta cercando di calcolare il prodotto tra **`S m`** (il primo parametro) e **`n`** (il secondo parametro). Matematicamente, stai calcolando:
$(1+m)×n$.

Per la proprietà distributiva della moltiplicazione rispetto all'addizione, sappiamo che questa espressione si può riscrivere come: $n+(m×n)$.

## Caso dell’elevamento a potenza

Stesso discorso della moltiplicazione:

```
def pow: nat -> nat -> nat
| O, n => S O
| S m, n => prod n (pow m n)
termination_by structural x => x
```

## Concatenazione di due liste

```
def concat : list X -> list X -> list X
| nil, l₂ => l₂
| cons x l, l₂ => cons x (concat l l₂)
termination_by structural x => x
```

Il risultato saranno le due liste concatenate, ordinate, visto che $l$ è stata aggiunta in testa a $l_2$, e successivamente $x$ in testa al risultato.

## Insert ordinata

```
def insert: List Nat -> Nat -> List Nat
| [], x => x::[]
| y::l, x => if x ≤ y then x::y::l else y::(insert l x)
```

In sintesi:

- **`x::y::l`** (ramo *then*) inserisce **`x`** salvando **`y`**.
- **`y::(insert l x)`** (ramo *else*) salva **`y`** in testa e continua a scendere ricorsivamente nella lista per trovare il posto giusto per **`x`**.