/-

Riempire i seguenti dati con i membri del gruppo, formando gruppi da 2
 
Matricola: __________________  Cognome: ____________________ Nome: _______________________  
Matricola: __________________  Cognome: ____________________ Nome: _______________________  

Ricordatevi di salvare spesso, scaricando su disco il file modificato.
Nel caso il sistema smetta di funzionare, per farlo ripartire ricaricare la pagina premendo invio sulla URL della pagina.
Alla fine dell'esercitazione o del tempo consegnate il file seguendo i seguenti passi (1 e 3 dati da una shell):
 1.     rm ~/Downloads/Lean4WebDownload.lean
 2.     scaricate nuovamente il file
 3.     ~sacerdot/logica2223/ConsegnaLogica ~/Downloads/Lean4WebDownload.lean

Leggete la totalità del file che alterna definizioni di tipi induttivi, esempi di funzioni ricorsive, test per le
funzioni implementate ed esercizi, ovvero funzioni da implementare

-/


-- Ignorate la seguente linea che disabilita certi warning
set_option linter.unusedVariables false

---------- PRIMA PARTE: I booleani ------------

-- Il tipo non ricorsivo dei booleani
--    B ::= tt | ff
-- quindi tt non prende input e ha tipo booleano
--      e ff non prende input e ha tipo booleano
inductive boolean : Type where
| tt : boolean
| ff : boolean
open boolean

-- L'and di due booleani per ricorsione (senza chiamate
-- ricorsive) sul primo booleano
--
-- NOTA: nelle sequenze di frecce nei tipi, dopo l'ultima
-- freccia si trova il tipo di ritorno mentre gli altri
-- sono i tipi degli argomenti; le frecce sono associative
-- a destra
--
-- Notate la sintassi Lean che nei lucidi scriviamo come
--   and tt b = b
--   and ff b = ff
-- In particolare nella sintassi ogni riga inizia con |
-- seguita dalla lista di pattern/parametri formali separati
-- da virgole; la freccia => viene usata al posto del =
-- per separare gli argomenti dal pattern
def and : boolean -> boolean -> boolean
| tt, b => b
| ff, b => ff

-- non cancellate le righe seguenti che testano la definizione
theorem test_and:
 and tt tt = tt ∧ and ff tt = ff ∧
 and tt ff = ff ∧ and ff ff = ff
:= by simp!

-- esercizio 1
-- L'or di due booleani per ricorsione (senza chiamate
-- ricorsive) sul primo booleano
def or : boolean -> boolean -> boolean
| tt, b => tt
| ff, b => b

-- non cancellate le righe seguenti che testano la definizione
theorem test_or:
 or tt tt = tt ∧ or ff tt = tt ∧
 or tt ff = tt ∧ or ff ff = ff
:= by simp!
#check _root_.or


-- esercizio 2
-- Il not di due booleani per ricorsione (senza chiamate
-- ricorsive) sull'argomento
def not : boolean -> boolean
| tt => ff
| ff => tt

theorem test_not: not tt = ff ∧ not ff = tt
:= by simp!
#check _root_.not

-- esercizio 3
-- L'implies di due booleani per ricorsione (senza chiamate
-- ricorsive) sul primo booleano
def implies : boolean -> boolean -> boolean
| tt, tt => tt
| ff, ff => tt
| ff, tt => tt
| tt, ff => ff

-- non cancellate le righe seguenti che testano la definizione
theorem test_implies:
 implies tt tt = tt ∧ implies ff tt = tt ∧
 implies tt ff = ff ∧ implies ff ff = tt
:= by simp!
#check _root_.implies

-- esercizio 4
-- Il coimplies di due booleani per ricorsione (senza chiamate
-- ricorsive) sul primo booleano
-- SUGGERIMENTO: per definire uno dei casi potete riusare il not!
def coimplies : boolean -> boolean -> boolean
| tt, tt => tt
| tt, ff => ff
| ff, ff => tt
| ff, tt => ff

-- non cancellate le righe seguenti che testano la definizione
theorem test_coimplies:
 coimplies tt tt = tt ∧ coimplies ff tt = ff ∧
 coimplies tt ff = ff ∧ coimplies ff ff = tt
:= by simp!
#check _root_.coimplies


---------- SECONDA PARTE: I naturali ------------

-- Il tipo ricorisvo dei numeri naturali
--    N ::= O | S n
-- quindi O non prende input ed è un naturale
--      e S prende un naturale per formare un naturale
inductive nat : Type where
| O : nat
| S : nat -> nat
open nat

-- Pensate a (S n) come al "successore di n"
-- Nel definire le funzioni aritmetiche può essere utile
-- pensarlo come (il risultato di) 1+n

-- esempio
-- Somma di due numeri naturali
-- nel caso base (= non ricorsivo) O si scrive il risultato
-- nel caso ricosivo (S m) (il successore di m) si fa una chiamata
--  ricorsiva (sum m n) sapendo che risolve interamente il problema
--  di sommare m con n
--
-- INTUIZIONE: leggendo (S m) come 1+m, si vuole che (1+m)+n = 1+(m+n)
def sum : nat -> nat -> nat
| O, n => n
| S m, n => S (sum m n)  -- nota: sum m n è la chiamata di funzione
                         -- senza le parentesi S sum m n passerebbe a S 3 argomenti
-- La seguente riga fa parte del comando def
-- Vi spiegherò alla prossima lezione a cosa serve
termination_by structural x => x

-- Questo è solo un test, non garantisce la correttezza del codice
theorem test_sum:
 sum O (S (S O)) = S (S O) ∧
 sum (S (S O)) (S (S (S (S O)))) = S (S (S (S (S (S O)))))
:= by simp!

-- esercizio 5
-- Prodotto di numeri naturali
-- SUGGERIMENTO: nel caso ricorsivo pensate a cosa volete per
--   (1+m)*n
-- e fate la chiamata ricorsiva (m*n)
-- La chiamata ricorsiva (prod m n) risolve interamente il problema
-- di moltiplicare m per n
def prod: nat -> nat -> nat
| O, n => O
| S m, n => sum n (prod m n)
termination_by structural x => x

-- Questo è solo un test, non garantisce la correttezza del codice
theorem test_prod:
 prod O (S (S O)) = O ∧
 prod (S (S O)) (S (S (S O))) = S (S (S (S (S (S O)))))
:= by simp!
#check test_prod


-- esercizio 6
-- Elevamento a potenza
--    pow m n
-- deve implementare n elevato alla m
-- (osservate che l'esponente è il primo input)
--
-- Per il caso ricorsivo chiedetevi quanto deve fare
--   n^(m+1)
-- e riusate funzioni implementate in precedenza
def pow: nat -> nat -> nat
| O, n => S O
| S m, n => prod n (pow m n)
termination_by structural x => x

-- Questo è solo un test, non garantisce la correttezza del codice
theorem test_pow:
 pow (S (S O)) O = O ∧
 pow (S (S O)) (S O) = S O ∧
 pow (S (S O)) (S (S O)) = S (S (S (S O)))
:= by simp!
#check test_pow


-- esercizio 7
-- Predecessore di un numero naturale
--   pred n
-- calcola il predecessore di n dove scegliamo pred O = O
def pred: nat -> nat
| O => O
| S n => n

theorem test_pred:
 pred O = O ∧ pred (S O) = O ∧ pred (S (S (S O))) = (S (S O))
:= by simp!
#check test_pred

-- esercizio 8
-- Test di diversità da zero
--   is_not_zero n
-- restituisce il booleano tt sse n non è O
def is_not_zero: nat -> boolean
| O => ff
| S n => tt

theorem test_is_not_zero:
 is_not_zero O = ff ∧ is_not_zero (S (S O)) = tt
:= by simp!
#check test_is_not_zero

-- esercizio 9
-- Test per il minore uguale fra naturali
--    leq m n
-- deve restituire il booleano tt sse m ≤ n
-- SUGGERIMENTO: nel caso ricorsivo
--    leq (S m) n
-- potete fare la chiamata ricorsiva (leq m (pred n))
-- combinandola (come?) con la chiamata (is_not_zero n)
def leq: nat -> nat -> boolean
| O, n => tt
| m, O => ff
-- Se definisci la funzione su un generico m, non hai modo di "ridurre" il problema. Usando S m, stai dicendo a Lean: "Supponiamo che il primo numero sia il successore di qualcosa (chiamiamolo m)". Nella chiamata ricorsiva, userai solo m; Poiché m è più piccolo di S m, il calcolo è destinato a finire quando si raggiunge il caso base O. Se usassi m in input e chiamassi leq m (pred n), Lean non potrebbe sapere se m sta diventando più piccolo. In effetti, m rimarrebbe identico a se stesso in ogni chiamata, portando a una ricorsione infinita.
| S m, n => and (is_not_zero n) (leq m n)

termination_by structural x => x

theorem test_leq:
 leq O (S (S O)) = tt ∧
 leq (S (S O)) O = ff ∧
 leq (S O) (S O) = tt
:= by simp!
#check test_leq


---------- TERZA PARTE: Le liste ------------

-- Liste di elementi di tipo X
--    L ::= nil | cons X L
-- nil ha tipo list X
-- cons prende la testa di tipo X e la coda di tipo list X
--   per formare una lista di elementi di tipo X
inductive list (X: Type) : Type where
| nil : list X
| cons : X -> list X -> list X
open list

-- esempio
-- Data una lista di booleani, restituire tt sse tutti
-- gli elementi sono uguali a tt
-- NOTA: se la lista è vuota contiene l'insieme vuoto
--  di elementi e tutti gli elementi dell'insieme vuoto
--  hanno tutte le proprietà!
def all_tt: list boolean -> boolean
| nil => tt
| cons x l => and x (all_tt l)
termination_by structural x => x

theorem test_all_tt:
 all_tt (cons tt (cons tt nil)) = tt ∧
 all_tt (cons tt (cons ff (cons tt nil))) = ff
:= by simp!

-- esercizio 10
-- Data una lista di booleani, restituire tt sse
-- la lista contiene almeno un elemento uguale a tt
-- NOTA: la lista vuota contiene l'insieme vuoto di
-- elementi e pertanto NON contiene almeno un tt
def any_tt: list boolean -> boolean
| nil => ff
-- Il risultato è vero se l'elemento corrente x è tt oppure se c'è un tt da qualche parte nel resto della lista l.
| cons x l => or x (any_tt l)
termination_by structural x => x

theorem test_any_tt:
  any_tt nil = ff ∧
  any_tt (cons ff (cons ff nil)) = ff ∧
  any_tt (cons ff (cons tt (cons ff nil))) = tt
:= by simp!
#check test_any_tt


-- esercizio 11
-- Data una lista di naturali e un naturale b, restituire
-- tt sse tutti i naturali nella lista sono minori o uguali
-- di b
def all_leq: list nat -> nat -> boolean
| nil, O => tt
| nil, S b => tt
| cons x l, b => and (leq x b) (all_leq l b)
termination_by structural x => x

theorem test_all_leq:
 all_leq nil (S O) = tt ∧
 all_leq (cons O (cons (S O) nil)) (S O) = tt ∧
 all_leq (cons (S O) (cons O nil)) O = ff
:= by simp!
#check test_all_leq


-- esercizio 12
-- Data una lista di naturali, calcolare il prodotto di
-- tutti i numeri nella lista
-- NOTA: quando si itera un'operazione su tutti gli elementi
-- di un insieme/lista, nel caso insieme/lista vuota si restituisce
-- sempre l'elemento neutro dell'operazione, che nel caso del prodotto
-- è 1 poiché per ogni n si ha 1*n=n
def prodL: list nat -> nat
| nil => S O
| cons x l => prod x (prodL l)
termination_by structural x => x

theorem test_prodL:
 prodL nil = S O ∧
 prodL (cons (S O) (cons (S (S O)) nil)) = S (S O)
:= by simp!
#check test_prodL

-- esercizio 13
-- Concatenazione di due liste
-- La concatenazione di una lista l₁ con una lista l₂ è quella
-- lista che ha prima tutti gli elementi di l₁ seguiti da tutti quelli
-- di l₂
def concat : list X -> list X -> list X
| nil, l₂ => l₂
-- Prendi la testa x della prima lista e mettila davanti al risultato della concatenazione tra il resto della prima lista l e la seconda lista l₂
| cons x l, l₂ => cons x (concat l l₂)
termination_by structural x => x

theorem test_concat:
  concat (cons tt (cons ff nil)) (cons tt (cons tt nil)) =
   cons tt (cons ff (cons tt (cons tt nil)))
:= by simp!
#check test_concat

---------- QUARTA PARTE: Alberi binari ------------

-- Alberi binari di naturali
--   T ::= empty | node T nat T
-- quindi empty ha tipo T
--      e node prende un T, un nat e un altro T per formare un T
inductive T : Type where
| empty: T
| node: T -> nat -> T -> T
open T

-- esercizio 14
-- Sommare tutti i numeri contenuti in un albero binario di naturali
-- E' possibile fare chiamate ricorsive su entrambi i sottoalberi di un nodo
def sumT: T -> nat
| empty => O
| node l n r => sum n (sum (sumT l) (sumT r))
termination_by structural x => x

theorem test_sumT:
  sumT empty = O ∧
  sumT (node (node empty (S O) empty) (S O) empty) = S (S O)
:= by simp!
#check test_sumT


-- esercizio 15
-- Dato un albero binario di naturali, restituire una lista
-- contenente tutti e soli i numeri naturali contenuti nell'albero,
-- con la relativa molteplicità (esempio: se un numero compare 3 volte
-- nell'albero in input deve comparire 3 volte nella lista in output)
-- I naturali devono comparire nella lista nello stesso ordine con cui
-- compaiono nell'albero scritto in forma testuale (vedi funzione di test)
-- SUGGERIMENTO: ricordarsi della funzione concat
def list_of_T: T -> list nat
…
termination_by structural x => x

theorem test_list_of_T:
  list_of_T empty = nil ∧
  list_of_T (node (node empty (S O) empty) (S (S O)) (node empty (S O) empty)) =
   cons (S O) (cons (S (S O)) (cons (S O) nil))
:= by simp!
#check test_list_of_T

