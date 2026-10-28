/*Una sezione-acritica-unificante (SAU) è una sequenza di
istruzioni che può essere eseguita contemporaneamente da
più processi, ma i processi possono uscirne solo quando
tutti i processi che stanno eseguendo la SAU ne completano
l'esecuzione. Ogni processo chiama:*/
SAU_enter();
... codice SAU;
SAU_exit();
/*Scrivere le funzioni SAU_enter e SAU_exit mediante l'uso
di semafori.*/

semaphore mutex init 1, s init 0;
int value = 0, es = 0, we = 0; // eseguendo_sau, waiting_end

void SAU_enter()
{
    mutex.P();
    es++;
    mutex.V();
}

void SAU_exit()
{
    mutex.P();
    es--;
    if (es > 0)
    {
        we++;
        mutex.V();
        s.P();
        we--;
    }
    // SU
    if (we > 0)
        s.V();
    else
        mutex.V();
}