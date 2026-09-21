- [[UNIBO_ricky/primo_anno/Logica/Appunti/Assiomi|Assiomi]]
- [[UNIBO_ricky/primo_anno/Logica/Appunti/Differenza tra prova intuizionista e classica|Differenza tra prova intuizionista e classica]]
- [[UNIBO_ricky/primo_anno/Logica/Appunti/Ricorsione strutturale|Ricorsione strutturale]]
- [[UNIBO_ricky/primo_anno/Logica/Appunti/Metodologia delle Dimostrazioni Formali|Metodologia delle Dimostrazioni Formali]]

---

# **Deduzione naturale per la logica proposizionale**
*(Slide di riferimento: [[UNIBO_ricky/primo_anno/Logica/lucidi/slides_deduzione_naturale.pdf|slides_deduzione_naturale.pdf]], [[UNIBO_ricky/primo_anno/Logica/lucidi/slides_semantica_intuizionista.pdf|slides_semantica_intuizionista.pdf]], [[UNIBO_ricky/primo_anno/Logica/lucidi/slides_semantica_classica.pdf|slides_semantica_classica.pdf]], [[UNIBO_ricky/primo_anno/Logica/lucidi/slides_proprieta_connettivi.pdf|slides_proprieta_connettivi.pdf]])*

Ti verrà presentato un ragionamento, spesso formulato in linguaggio naturale (ad esempio una frase con "Se... allora...", "Quando...", ecc.), che dovrai formalizzare. Il tuo compito sarà quello di **verificare la correttezza del ragionamento costruendo un albero di deduzione naturale**. È quasi sempre specificato di preferire una prova intuizionista rispetto a una classica, ove possibile.

# **Teoria assiomatica degli insiemi**
*(Slide di riferimento: [[UNIBO_ricky/primo_anno/Logica/lucidi/slides_set_theory.pdf|slides_set_theory.pdf]], [[UNIBO_ricky/primo_anno/Logica/lucidi/slides_relations_functions.pdf|slides_relations_functions.pdf]])*

Dovrai svolgere una dimostrazione logica (valida nel prim'ordine) per verificare una determinata proprietà o relazione tra insiemi. In questo tipo di esercizio è fondamentale **esplicitare l'enunciato di tutti gli assiomi di teoria degli insiemi che utilizzi** (come l'assioma dell'intersezione, dell'unione o di separazione) prima e durante i passaggi della dimostrazione. Fai molta attenzione in questo esercizio a non confondere le regole di introduzione ed eliminazione per i quantificatori o a non postulare insiemi inesistenti.

# **Implementazione di funzioni per ricorsione strutturale**
*(Slide di riferimento: [[UNIBO_ricky/primo_anno/Logica/lucidi/slides_ricorsione_induzione.pdf|slides_ricorsione_induzione.pdf]])*

In questo esercizio viene richiesto di implementare una funzione che opera su strutture dati (come liste di numeri, liste prive di duplicati, relazioni o stringhe RLE) **utilizzando esclusivamente la ricorsione strutturale** (vedi esempi in [[Ricorsione strutturale]]). Generalmente, dovrai anche definire delle funzioni ausiliarie; le regole richiedono di commentare ogni funzione ausiliaria specificando **cosa fa** (il suo scopo) e non come lo fa a livello di codice.

# **Dimostrazioni per induzione strutturale**
*(Slide di riferimento: [[UNIBO_ricky/primo_anno/Logica/lucidi/slides_ricorsione_induzione.pdf|slides_ricorsione_induzione.pdf]], [[UNIBO_ricky/primo_anno/Logica/lucidi/slides_prove.pdf|slides_prove.pdf]])*

Dovrai dimostrare formalmente un teorema o una proprietà matematica riguardante funzioni o strutture dati (liste, [[Alberi Binari|alberi binari]], ecc.) procedendo per **induzione strutturale**. L'esercizio richiede la stesura rigorosa della dimostrazione, indicando chiaramente i casi base, l'ipotesi induttiva e i passaggi logico-matematici che portano all'uguaglianza o alla tesi. A volte potrebbe esserti richiesto di enunciare e dimostrare prima un *lemma ausiliario* utile alla prova finale.

# **Deduzione naturale al prim'ordine**
*(Slide di riferimento: [[UNIBO_ricky/primo_anno/Logica/lucidi/slides_deduzione_naturale_prim_ordine.pdf|slides_deduzione_naturale_prim_ordine.pdf]], [[UNIBO_ricky/primo_anno/Logica/lucidi/slides_primo_ordine.pdf|slides_primo_ordine.pdf]])*

L'ultimo scoglio è la logica del prim'ordine pura: riceverai un enunciato logico simbolico contenente quantificatori universali $\forall$ ed esistenziali $\exists$. Dovrai applicare le **regole della deduzione naturale per i quantificatori**, partendo dalle ipotesi per arrivare alla tesi, sempre provando prima a trovare una prova intuizionista se fattibile.

*(Nota: a seconda dell'appello, l'esercizio di programmazione ricorsiva e quello di induzione potrebbero essere uniti sotto uno stesso blocco e un altro argomento esploso su due esercizi, ma le 5 competenze testate rimangono sempre esattamente le stesse).*

# Ricorsione
*(Esercitazioni e codice sorgente Lean: [[UNIBO_ricky/primo_anno/Logica/Lean/ricorsione/101225.lean|101225.lean]] e [[UNIBO_ricky/primo_anno/Logica/Lean/ricorsione/171225.lean|171225.lean]])*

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