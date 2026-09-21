# *diff-list* 20260203

![image.png](Ricorsione%20strutturale/image.png)

```jsx
dl([]) = []
dl(hd::tl)=(hd-head(tl))::dl(tl)

head([])=[]
head(hd::tl)=hd

dl^-1([])=[]
dl^-1(hd::tl)=(hd+head(dl^-1(tl)))::dl^-1(tl)
```

b) Dobbiamo dimostrare che $\forall L.dl^{-1}(dl(L))=L$. Procediamo per induzione strutturale su L.

- Caso $[]$: dobbiamo dimostrare $dl^{-1}(dl([]))=[]$, ovvero $[]=[]$. Ovvio.
- Caso $hd::tl$: dobbiamo dimostrare $dl^{-1}(dl(hd::tl))=hd::tl$, ovvero $dl^{-1}((hd-head(tl))::dl(tl))=hd::tl$, ovvero $(hd-head(tl))+head(dl^{-1}(dl(tl))=hd::tl$. Per ipotesi induttiva sappiamo $dl^{-1}(dl(tl))=tl \space (\mathrm{II})$. Per $\mathrm{II}$ è sufficiente dimostrare $(hd-head(tl))+head(tl))=hd::tl$, ovvio.

# *tran*

tran(R) = ∀x, y, z.(⟨x, y⟩ ∈ R ∧ ⟨y, z⟩ ∈ R ⇒ ⟨x, z⟩ ∈ R).

T([])=[]

T(c::L)=if not mem(c.1, T(L)) then add(c, T(L)) else T(L)

add(c,[])=c:[]

add(c,d::L)= if c.2 == d.1 && !mem(<c.1,d.2>,add(c,L) && c.1==d.2 && !mem(<c.2,d.1>,add(c,L)) then

<c.1,d.2>::<c.2,d.1>::d::add(c,L);

# *A\B*

![image.png](Ricorsione%20strutturale/image%201.png)

Devo dimostrare

## Codice ed Esercizi Lean

> [!example] File di codice collegati
> - [[UNIBO_ricky/primo_anno/Logica/Lean/codiceCoen/permut.lean|permut.lean]] — Definizione ed esempi di permutazioni e inserimenti in Lean
> - [[UNIBO_ricky/primo_anno/Logica/Lean/fatti/fatto1.lean|fatto1.lean]] — Dimostrazioni formali e fatti in Lean (Fatto 1)
> - [[UNIBO_ricky/primo_anno/Logica/Lean/fatti/fatto2.lean|fatto2.lean]] — Dimostrazioni formali e fatti in Lean (Fatto 2)
> - [[UNIBO_ricky/primo_anno/Logica/Lean/ricorsione/101225.lean|101225.lean]] — Esercizi di ricorsione strutturale del 10/12/25
> - [[UNIBO_ricky/primo_anno/Logica/Lean/ricorsione/171225.lean|171225.lean]] — Esercizi di ricorsione strutturale del 17/12/25
> - [[UNIBO_ricky/primo_anno/Logica/Lean/ricorsione/fatti/101225.lean|101225.lean]] — Dimostrazioni di ricorsione strutturale svolte
> - [[UNIBO_ricky/primo_anno/Logica/Lean/ricorsione/fatti/171225.lean|171225.lean]] — Dimostrazioni di ricorsione strutturale svolte (17/12)

