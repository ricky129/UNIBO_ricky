# Metodo di Newton

Date: December 7, 2025
Created by: Riccardo Marchesini
Last updated time: December 8, 2025 3:16 PM

# Il problema

Il problema è lo stesso del [metodo del punto fisso](https://www.notion.so/Metodo-del-punto-fisso-2bbfe7ed7dea8063a306f06794022750?pvs=21), ma ristretto al caso in cui la velocità di convergenza è quadratica invece che lineare, ovvero il caso in cui:

$$
Φ(x^*)=\frac{1}{f'(x^*)}\text{, con }f'(x^*)\neq0
$$

Per ottenere ciò, si pone:

$$
Φ(x)=\frac{1}{f'(x)}
$$

![image.png](Metodo%20di%20Newton/image.png)

---

# Convergenza locale del metodo di Newton

Sia:

- $x^∗ \text {uno zero di} f(x) \text {, ovvero }f(x^*)=0 \text {, (che corrisponde a } x^*=g(x^*)$
;
- $\exists Iρ=[x^∗−ρ,x^∗+ρ]⊆[a,b]$;
- $f(x)\in C^2(I_\rho) \text{ o persino }C^3\text{ per le stime di errore}$;
- $f’(x) \neq 0 \forall x \in I_\rho \text{ affinché } \frac{f(x)}{f’(x)} \text{ esista}$;
- $f’’(x) \neq 0 \text{ o, equivalentemente, } g’’(x)\neq 0$;
- $g(Iρ)⊆Iρ \text { (stabilità locale)}$

$$
\implies \forall x_0 \in I_\rho, \{x_k\} \text{ è ben definita in }I_\rho \text{ e} \lim_{k \to \infty} \{x_k\} = x^* \text { con ordine quadratico}
$$

---

# Ma nell’atto pratico, cosa cambia?

- Rimuoviamo il concetto di **contrazione generica** $L$ ****e lo sostituiamo con **condizioni sulle derivate in** $x^*$**;**
- La convergenza è **sempre quadratica**;
- Non devo trovare/scegliere $a, b, g(x)$, ma solo $f(x) \text { e } f’(x)$;
- A differenza del punto fisso generico, il metodo di Newton **non garantisce quasi mai la convergenza globale**, funziona solo se $x_0$ è "abbastanza vicino" alla soluzione (convergenza locale);
- **I criteri di arresto** del metodo di newton **sono gli stessi** del metodo delle approssimazioni successive;
- La complessità computazionale del metodo di Newton è pari ad **una valutazione della funzione e una valutazione della derivata prima per passo;**
- Se la complessità di $f′$ è analoga a quella di $f$ , si dice che il metodo richiede due valutazioni di funzioni per passo.

---

# Codice

```python
from numpy import ???

# Definisci la funzione e la sua derivata
def f(x):
    return ???

def Df(x):
    return ???

def newton(f,Df,x0,errorTol,errorTol2,maxIter=20):

    x=x0
    errorestimate=1
    functionestimate=1
    k=0
    # Controlla entrambe le tolleranze e il numero massimo di iterazioni
    while ((errorestimate >= errorTol or functionestimate >= errorTol2) and k<maxIter):
        fx=f(x)
        Dfx=Df(x)
        # Verifica se la derivata è nulla per evitare divisioni per zero
        if Dfx == 0:
             raise ValueError("La derivata è nulla in x = {}. Il metodo di Newton non può procedere.".format(x))
        x-=fx/Dfx
        errorestimate=abs(fx/Dfx)
        functionestimate=abs(fx)
        k=k+1
    return(x,errorestimate,functionestimate,k)

x0=1.
(zero,error,functionvalue,iterations)=newton(f,Df,x0,1.e-6,1.e-7)

print("zero:",zero,"\nerror:",error,"\nfunctionvalue:",functionvalue,"\niterations:",iterations)
```