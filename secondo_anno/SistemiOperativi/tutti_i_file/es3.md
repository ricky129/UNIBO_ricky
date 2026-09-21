[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

```c
/*
 * Definire una struct per rappresentare un punto in un piano
 * bidimensionale. Scrivere una funzione che calcoli la distanza
 * tra due punti.
 */

#include <stdio.h>
#include <math.h>

struct point {
    double x;
    double y;
};

double distance(struct point p1, struct point p2) {
    double dx = p1.x - p2.x;
    double dy = p1.y - p2.y;
    return sqrt(dx*dx + dy*dy);
}

int main() {
    struct point p1 = {1.0, 2.0};
    struct point p2 = {4.0, 6.0};

    printf("La distanza tra (%.2f, %.2f) e (%.2f, %.2f) e' %.2f\n",
           p1.x, p1.y, p2.x, p2.y, distance(p1, p2));

    return 0;
}


```
