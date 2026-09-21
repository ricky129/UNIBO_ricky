[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

```c
/*
 * Questo programma implementa una semplice lista concatenata.
 */
#include<stdio.h>
#include<stdlib.h>

typedef struct Node {
    int value;
    struct Node* next;
} Node;

/*
 * Inserisce un nuovo nodo in testa alla lista.
 */
void insert_head(Node** head, int value) {
    Node* new_node = malloc(sizeof(Node));
    new_node->value = value;
    new_node->next = *head;
    *head = new_node;
}

/*
 * Stampa i valori dei nodi nella lista.
 */
void print_list(Node* head) {
    Node* current = head;
    while (current != NULL) {
        printf("%d -> ", current->value);
        current = current->next;
    }
    printf("NULL\n");
}

/*
 * Libera la memoria occupata dalla lista.
 */
void free_list(Node* head) {
    Node* current = head;
    while (current != NULL) {
        Node* next = current->next;
        free(current);
        current = next;
    }
}

int main() {
    Node *head = NULL;
    
    insert_head(&head, 1);
    insert_head(&head, 2);
    insert_head(&head, 3);

    print_list(head);
    free_list(head);

    return 0;
}
```
