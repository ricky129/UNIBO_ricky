-- Problema 5: dato un numero x e una lista di liste di numeri LL
-- inserire x in testa a ognuna delle liste di LL
-- Esempio:
-- inserth 1 [[2, 3], [4, 5]] = [[1, 2, 3], [1, 4, 5]]
def inserth : Nat -> List (List Nat) -> List (List Nat)
  | x, [] => []
  | x, L::LL => (x::L) ::  inserth x LL
#eval inserth 1 [[1, 2, 3], [2, 1, 3]]

-- Prolema 4: date due liste concatenarle
-- Esempio:
-- conc [1, 2], [3, 4] = [1, 2, 3, 4]
def conc : List X -> List X -> List X -- codice polimorfo che funziona anche con i numeri
  | [], L₂ => L₂
  | (h::tl), L₂ => h :: (conc tl L₂)
#eval conc [1, 2] [3, 4]

-- Problema 3: dato un numero x e una lista di numeri L
-- restituire la lista di liste ottenuta inserendo x in tutte le possibili posizioni di L
-- Esempio:
-- insert 1 [2, 3] = [[1, 2, 3], [2, 1, 3], [2, 3, 1]]
def insert : Nat -> List Nat -> List (List Nat)
  | x, [] => [[x]] -- (x::[]) :: []
  | x, h::L => (x::h::L) :: inserth h (insert x L)
#eval insert 1 [2, 3]

-- Problema 2: dato un numero x e una lista di liste di numeri LL
-- restituire la lista ottenuta inserendo x in tutte le possibili posizioni, in ognuna delle liste di LL
-- Esempio:
-- insertll 1 [[2, 3], [3, 2]] = 
-- [[1, 2, 3], [2, 1, 3], ...]
def insertll : Nat -> List (List Nat) -> List (List Nat)
-- L appartiene permutato alla lista vuota è x ∈ ∅ → ⊥
  | x, [] => []
  | x, L::LL => conc (insert x L) (insertll x LL)
#eval insertll 1 [[2, 3], [3, 2]]

-- Problema 1: data una lista di numeri naturali L
-- restituire come lista l'insieme di tutte le permutazioni di L
-- Esempio: 
-- permut [1, 2, 3] = (che sarebbe uguale a 1::2::3::0)
-- [ [1, 2, 3], [2, 1, 3], ...]

def permut : List Nat -> List (List Nat)
-- devo definire i vari pattern
-- lista vuota che si permuta solo nella lista vuota
  | [] => [] :: []
-- lista non vuota che si permuta inserendo h in tutte le permutazioni di tl (che chiama tutte le altre funzioni)
  | h::tl => insertll h (permut tl)
#eval permut [1, 2, 3]
