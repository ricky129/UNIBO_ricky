[[UNIBO_ricky/primo_anno/Algoritmi/Appunti/Algoritmi e strutture dati|← Algoritmi e strutture dati]]

Gli heap sono **alberi binari quasi perfetti**, ovvero alberi perfetti fino al livello h-1, in cui tutti i nodi a livello $h$ sono “compattati” a sinistra. I nodi interni hanno grado 2, meno al più uno. Se l'albero binario avesse l'ultimo livello tutto pieno, sarebbe comunque quasi perfetto perché i nodi sono riempiti rigorosamente da sinistra verso destra senza lasciare buchi, e la lettura in ampiezza funziona ancora. Un d-heap con $n$ nodi ha altezza $O(log_d n).$

Un albero binario quasi perfetto è un albero max-heap sse ad ogni nodo $i$ viene associato un valore $A[i]$ t.c. $A[Parent(i)] ≥ A[i]$.

# Operazioni

## fixHeap $O(n \log n)$

L'operazione fixHeap ripristina il max-heap: se $x$ non è $≥$ dei figli, si può scambiare $x$ con il figlio con valore maggiore e procedere ricorsivamente.

```java
// c è l'indice dell'ultimo elemento dell'heap
function fixHeap(int S[], int c, int i) {
	if (2 * i > c)
		return;
	int max = 2 * i; // figlio sinistro
	if (2 * i + 1 <= c && S[2 * i] < S[2 * i + 1])
		max = 2 * i + 1; // figlio destro
	if (S[i] < S[max]) {
		int temp = S[max]; // risulta necessario fare lo
		S[max] = S[i]; // swap tra padre e figlio con
		S[i] = temp; // valore massimo
		fixHeap(S, c, max); // si continua ricorsivamente
	}
}
```

![image.png](Heap/image.png)

## Heapify $O(n)$

```java
function heapify(int S[], int n, int i) {
	if (i > n)
		return;
	heapify(S, n, 2 * i); // crea heap radicato in S[2*i (figlio sinistro)]
	heapify(S, n, 2 * i + 1); // crea heap radicato in S[2*i+1 (figlio destro)]
	fixHeap(S, n, i);
}
// per trasformare un array S in uno heap:
heapify(S, S.length, 1 );
```

- `S[]` è un array (arbitrario); assumiamo che lo heap abbia n elementi `S[1], ..., S[n]`;
- `i` è l'indice dell'elemento che diventerà la radice dello heap, `i`≥1;
- `n` indica l'indice dell'ultimo elemento dello heap.

## Heapsort $O(n\log n)$

1. Costruire un max-heap a partire dal vettore $A[]$ originale, mediante l'operazione heapify;
2. Estrarre il massimo ( findMax + deleteMax ) lo heap si contrae di un elemento;
3. Inserire il massimo in ultima posizione di $A[]$;
4. Ritornare al punto 2. finché lo heap diventa vuoto.

```java
function heapSort(int S[]) {
	heapify(S, S.length, 1);
	for (int c = S.length; c > 1; c--) {
		int k = findMax(S);
		deleteMax(S, c);
		S[c] = k;
	}
}
```

# Costi

![image.png](Heap/image%201.png)