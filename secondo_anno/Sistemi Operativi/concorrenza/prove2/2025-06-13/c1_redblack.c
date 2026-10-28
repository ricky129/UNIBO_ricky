/*Esistono due tipi di processo, neri e rossi. i processi
neri chiamano la funzione meanblack mentre i processi
rossi Chiamano meanred. Entrambe le funzioni restituiscono
la media dei valori passati da una chiamata di meanblack e
una di meanred. Per fare il calcolo ogni chiamata di un
Processo rosso (meanred) deve sincronizzarsi con una
chiamata di un processo nero (meanblack) e viceversa. Se
la prima chiamata ê una meanblack il processo chiamante
attende, auando Successivamente un processo rosso chiama
meanred entrambi i processi si sbloccano ed entrambe le
funzioni devono restituire lo stesso valore (la media dei
valori del parametro v). Se non arrivano chiamate di
meanred i processi neri che chiamano meanblack devono
attendere in ordine FIFO. Lo stesso vale anche per i
processi meanred fino ad una Chiamata di meanblack. I
monitor rb deve usare una sola variabile di condizione e
nessuna coda/lista/array, solo valori scalari (int o
float).*/

float other, result;
int nr = 0, nb = 0;
condition c;

float meanblack(float f)
{
    if (nr == 0)
    {
        nb++;
        other = f;
        c.wait();
        nb--;
        return result;
    }

    result = (other + f) / 2;
    c.signal();
    return result;
}

float meanred(float f)
{
    if (nb == 0)
    {
        nr++;
        other = f;
        c.wait();
        nr--;
        return result;
    }

    result = (f + other) / 2;
    c.signal();
    return result;
}