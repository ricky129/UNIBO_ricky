from numpy import exp


# Definisci la funzione e la sua derivata
def f(x):
    return exp(x) - 3*x

def Df(x):
    return exp(x) - 3 # Derivata corretta (exp(x) - 3)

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
