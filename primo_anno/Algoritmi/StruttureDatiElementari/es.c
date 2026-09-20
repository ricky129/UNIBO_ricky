Node SEARCH(Node L, Key k){
  if (L.key == k)
    return L;
  if (L == NULL)
    return NULL;
  SEARCH(L.next, k);
} O(1)

Node DELETE(Node L, Key k){
  if (L == NULL)
    return NULL;
  if (L.key == k)
    return DELETE(L.next, k);
  else {
    /* DELETE ritorna il primo nodo succ a
     * L.next, senza la chiave k. */
    L.next = DELETE(L.next, k);
    return L;
  }
} \theta(n)

Node TAIL_INSERT(Node L, Key k){
  if (L == NULL)
    return Node(k);
  else {
    /* Cerco di riattaccare la lista
     * ogni volta perché può esserci il
     * caso in cui sono alla fine della
     * lista e debba attaccare la nuova
     * coda all'ultimo nodo.
     */
    L.next = TAIL_INSERT(L.next, k);
    return L;
  }
} \theta(n)

int COUNT(Node L, int acc){
  if (L == NULL)
    return acc;
  if (L == x)
    return COUNT(L.next, 1 + acc);
  else
    return COUNT(L.next, acc);
}

Node DELETE_EVEN(Node L){
  if (L == NULL)
    return NULL;
  if (L.key % 2 == 0)
    return DELETE_EVEN(L.next);
  else {
    /* A next viene assegnato il primo
     * nodo non pari, ovvero quello che
     * ritornerà, subito sotto, return L.
     */
    L.next = DELETE_EVEN(L.next);
    return L;
  }
} // theta(n)

Node DELETEANDDUPLICATE(Node L, int acc){
  if (L.key % 2 == 0)
    return DELETEANDDUPLICATE(L.next, 1 + acc);
  else {
    L.next = DELETEANDDUPLICATE(L.next, acc);
    /* Il costo di questa operazione può essere
     * sommatoria di n volte i, ovvero n volte duplicare
     * i "i" nodi a cui sono nell'iterazione. */
    for (int i = 0; i++; i < acc)
      L.next = L;
    return L;
  }
} // O(n^2)

void INSERTION_SORT(Node L){
  if (L == NULL || L.next == NULL)
    return;
  INSERT_RECURSIVE(L);
  INSERTION_SORT(L.next);
}

void INSERT_RECURSIVE(Node L){
  if (L.prev != NULL && L.key < L.prev.key) {
    swap(L, L.prev);
    INSERT_RECURSIVE(L.prev);
  }
}

void PUSH2(Stack S1,Stack S2, x){
  PUSH(S1, x);
  if (ISEMPTY(S2) || TOP(S2) >= x)
    PUSH(S2, x);
}

int POP2(Stack S1,Stack S2){
  if (!ISEMPTY(S1) && TOP(S1) == TOP(S2))
    POP(S2)
  return POP(S1);
}
