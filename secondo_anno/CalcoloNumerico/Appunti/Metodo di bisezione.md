[[UNIBO_ricky/secondo_anno/CalcoloNumerico/Appunti/Calcolo numerico|← Calcolo Numerico]]

Date: November 30, 2025
Created by: Riccardo Marchesini
Last updated time: February 6, 2026 9:23 AM

# Strategia per la Localizzazione dell'Intervallo $[a, b]$ per il Metodo di Bisezione

## 1. Disegno della Funzione (Python/matplotlib)

- Definisci la funzione `f(x)` in Python (ad esempio, usando numpy);
- Scegli un intervallo di visualizzazione ampio, basato sul dominio di `f(x)` e sui limiti noti, ad esempio `[-1, 1]` per la funzione `f(x)=cos(x)-x`;
- Traccia il grafico di `f(x)` (e l'asse `x`, `y=0`). Questo ti permette di vedere dove la curva attraversa l'asse orizzontale.

## 2. Identificazione del Cambio di Segno

- Osserva il punto in cui la funzione `f(x)` cambia da valori positivi `f(x) > 0` a valori negativi `f(x) < 0`, o viceversa;
- Ad esempio, per la funzione `cos(x) - x`, l'attraversamento avviene tra `0.50` e `0.75`.

## 3. Scelta degli Estremi $a$ e $b$

- Scegli `a` e `b` in modo che siano vicini al punto di cambio di segno che hai identificato graficamente;
- Il punto `a` deve avere un segno, e il punto `b` deve avere il segno opposto. In altre parole, deve valere la condizione fondamentale: `f(a) * f(b) < 0`;
- Ad esempio, se dal grafico vedi che `f(0.5)` è positivo e `f(0.75)` è negativo, puoi definire: `a = 0.5` e `b = 0.75`. Questo è il tuo intervallo di bracketing iniziale.

## 4. Applicazione del Metodo di Bisezione

- Una volta definito l'intervallo `[a, b]` in cui `f(a) * f(b) < 0`, puoi avviare l'algoritmo di bisezione, che restringe iterativamente questo intervallo fino al raggiungimento di una tolleranza richiesta (codice Python completo: [[UNIBO_ricky/secondo_anno/CalcoloNumerico/python/ZeriDiFunzione/bisezione.py|bisezione.py]]).

## Se ho più radici?

L’utilizzo di un metodo iterativo di tipo "aperto" come il [[Metodo del punto fisso]] o il [[Metodo di Newton]] è spesso consigliato rispetto alla bisezione quando si hanno più radici, per diverse ragioni.

| **Metodo** | **Metodo di Bisezione (Bracketing)** | **Metodi Aperti ([[Metodo di Newton|Newton]], [[Metodo del punto fisso|Punto Fisso]])** |
| --- | --- | --- |
| **Convergenza** | $f(a) \cdot f(b) < 0$ | Dipende dalla scelta di $x_0$ e dalle proprietà locali della funzione $f(x)$ e $f'(x)$. |
| **Velocità** | **Lenta**: convergenza lineare. | **Veloce**: convergenza superlineare o quadratica. |
| **Requisiti** | Intervallo $[a, b]$ con **cambio di segno**. | Singolo punto iniziale $x_0$ vicino alla radice desiderata. |
| **Radici Multiple** | Se l'intervallo contiene un numero dispari di radici, converge a una radice, **ma non si può scegliere quale**. | Converge alla radice **più vicina** a $x_0$, permettendoti di **mirare** alla radice specifica che vuoi trovare. |

## File di codice sorgente collegati

> [!example] Implementazioni ed esercizi di codice
> - [[UNIBO_ricky/secondo_anno/CalcoloNumerico/python/ZeriDiFunzione/bisezione.py|bisezione.py]] — Implementazione standard del metodo di bisezione
> - [[UNIBO_ricky/secondo_anno/CalcoloNumerico/codiceProf/zeri/bisezione.py|codiceProf/zeri/bisezione.py]] — Codice docente per il metodo di bisezione
> - [[UNIBO_ricky/secondo_anno/CalcoloNumerico/altro/bisezione.py|altro/bisezione.py]] — Variante implementativa del metodo di bisezione
> - [[UNIBO_ricky/secondo_anno/CalcoloNumerico/Homeworks/1/1.py|Homeworks/1/1.py]] — Script homework 1: zeri di funzione
> - [[UNIBO_ricky/secondo_anno/CalcoloNumerico/Homeworks/1/zeri.ipynb|Homeworks/1/zeri.ipynb]] — Notebook Jupyter homework 1: studio numerico e convergenza