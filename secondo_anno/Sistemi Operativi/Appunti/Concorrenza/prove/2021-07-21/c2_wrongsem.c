/*Quella che segue vorrebbe essere l'implementazione di un
semaforo unfair inizializzato a zero ma è errata. Mostrare
un caso nel quale il valore del semaforo (value) non venga
correttamente mantenuto. Correggere il codice usando il
passaggio del testimone (passing le batôn).*/

// senza passaggio del testimone
/*nella P(), value--; viene fatto solo nel ramo dell'else.
se un processo entra nel primo ramo dell'if, il valore non
viene decrementato quando viene svegliato.*/

// con il passaggio del testimone
/*Il valore non dev'essere incrementato se faccio il
passaggio del testimone, perché il numero di risorse
disponibili non è cambiato. Per cui "value++;" va spostato
dentro l'else della V(). Stessa per cosa per il mutex, se
passo il testimone a un altro processo non devo rilasciare
il mutex. Inoltre, quando un processo riceve il testimone,
ha già la mutex quindi non deve eseguire mutex.P();.*/

class wrongsem
{
    int value = 0, count = 0;
    semaphore mutex init 1;
    semaphore s init 0;

    void wV()
    {
        mutex.P();
        /*Se count > 0 => value == 0.*/
        if (/*value == 0 &&*/ count > 0)
            s.V();
        else
        {
            /*Nel passaggio del testimone, devo rilasciare
            il mutex solo se non c'è nessuno in coda.*/
            value++;
            mutex.V();
        }
        /*else
            value++;
        mutex.V();*/
    }

    void wP()
    {
        mutex.P();
        if (value == 0)
        {
            count++;
            mutex.V();
            s.P();
            /*Per via del passaggio del testimone, quando
            vengo svegliato ho già la mutex.*/
            // mutex.P();
            count--;
        }
        else
            value--;
        mutex.V();
    }
};

