/*process bohm[i, i=0,1] {
 for (;;) {
 m.pre(i);
 print(i);
 m.post(i);
 }
}
monitor m:
 condition ok[2];
 state = 0;
 procedure entry pre(int n) {
 if (state != n)
 ok[n].wait();
 }
 procedure entry post(int n) {
 state = 1 - state;
 ok[state].signal()
 }
}
..........
process bohs[i, i=0,1] {
 for (;;) {
 pre(i);
 print(i);
 post(i);
 }
}
void pre(int n) {
........
}
void post(int n) {
........
}*/
/*Scopo di questo esercizio è di studiare il comportamento
del programma composto dai processi bohm e dal monitor m
nella colonna di sinistra e di completare il programma
sulla destra in modo che abbia lo stesso comportamento ma
usi i semafori al posto del monitor e che sia minimale in
termini di numero di istruzioni e di variabili
utilizzate.*/

int state = 0, waiting[2](0);
semaphore mutex init 1, sems[](0);

process bohs[i, i = 0, 1]
{
    for (;;)
    {
        pre(i);
        print(i);
        post(i);
    }
}

void pre(int n)
{
    mutex.P();
    if (state != n)
    {
        waiting[n]++;
        mutex.V();   // Rilascio per permettere alla post() di entrare
        sems[n].P(); // Attesa: al risveglio ho il testimone (mutex)
        waiting[n]--;
    }
    // NOTA: Se state == n, il processo prosegue con il mutex già preso.
}

void post(int n)
{
    // Possiedo il mutex (ereditato o preso in pre)
    state = 1 - state;

    // SIGNAL (Passaggio del testimone)
    if (waiting[state] > 0)
        sems[state].V(); // Sveglio il successore e gli "passo" il mutex
    else
        mutex.V(); // Solo se nessuno aspetta libero il mutex per tutti
}