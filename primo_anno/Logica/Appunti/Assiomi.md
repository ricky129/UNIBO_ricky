[[UNIBO_ricky/primo_anno/Logica/Appunti/Esame Logica per l’Informatica|← Esame Logica per l’Informatica]]

**Assioma di estensionalità**
Due insiemi sono uguali se e solo se hanno gli stessi elementi:

$$
\forall A,B.(A=B\iff \forall X. (X \in A \iff X \in B))
$$

**Assioma dell'insieme vuoto**
Esiste un insieme che non contiene alcun elemento. Nelle dimostrazioni d'esame si usa solitamente con il simbolo dell'insieme vuoto $∅$:

$$
\forall X.X\notin \empty
$$

**Assioma di separazione**
Dato un insieme, è possibile formare il sottoinsieme dei suoi elementi che soddisfano una data proprietà $P$:

$$
\forall A,X. (X \in \{Y \in A | P(Y)\}\iff X \in A \land P(X))
$$

**Assioma dell'intersezione binaria**
L'intersezione di due insiemi $A$ e $B$ è formata dagli elementi che appartengono ad entrambi:

$$
\forall A,B,X.(X\in A\cap B\iff X\in A\land X\in B)
$$

**Assioma dell'unione binaria**
L'unione di due insiemi $A$ e $B$ contiene tutti gli elementi che appartengono ad $A$ oppure a $B$:

$$
\forall A,B,X. (X \in A\cup B)\iff X\in A\land X\in B)
$$

**Assioma del singoletto**
Dato un elemento $X$, esiste un insieme che contiene esclusivamente $X$

$$
\forall X,A.(A\in \{X\} \to A=X)
$$

**Assioma dell'insieme potenza o delle parti**
Esiste l'insieme di tutti i sottoinsiemi di un insieme dato:

$$
X\in 2^A\iff X\subseteq A
$$

Esistono altri tre assiomi della teoria di Zermelo-Fraenkel citati a lezione, che però raramente compaiono nelle deduzioni naturali dirette degli esami:

- **Assioma dell'infinito:** Esiste un insieme che contiene almeno tutti i numeri naturali.
- **Assioma di regolarità (o di fondazione):** Ogni insieme non vuoto ha un elemento dal quale è disgiunto.
- **Assioma di rimpiazzamento:** Intuitivamente, l'immagine di un insieme rispetto a una formula che descrive una funzione è a sua volta un insieme.

---
### Lucidi e materiali correlati
- [[UNIBO_ricky/primo_anno/Logica/lucidi/slides_set_theory.pdf|slides_set_theory.pdf]] — Teoria assiomatica degli insiemi
- [[UNIBO_ricky/primo_anno/Logica/lucidi/slides_relations_functions.pdf|slides_relations_functions.pdf]] — Relazioni e funzioni