/*Definiamo col nome di semaforo monobinario un semaforo
che può assumere solamente i valori zero e uno. Come un
semaforo binario ordinario una operazione monoP quando il
semaforo ha valore zero deve bloccare il processo
chiamante, altrimenti porta il valore del semaforo da 1 a
0. Quando il valore del semaforo è zero, una operazione
monoV sblocca il primo processo bloccato, se ve ne sono,
altrimenti porta il valore da 0 a 1. Una operazione monoV
su un semaforo monobinario che ha valore 1 non produce
alcun effetto. Scrivere il monitor monobinarysem che
implementi i metodi monoP e monoV.*/

condition c;
int sem = 0, wp = 0;

void monoP()
{
    if (sem == 0)
    {
        wp++;
        c.wait();
        wp--;
    }
    else // nella else perché SU
        sem = 0;
}

void monoV()
{
    if (wp > 0)
        c.signal();
    else
        sem = 1;
}