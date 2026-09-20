/*
 * Questo programma implementa una lista concatenata con inserimento
 * in testa e stampa ricorsiva in ordine inverso.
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
Node* insert_head(Node* head, int value){
	Node* tmp = malloc(sizeof(Node));
	tmp->value = value;
	tmp->next = head;
	return tmp;
}

/*
 * Stampa i valori dei nodi nella lista in ordine inverso
 * utilizzando la ricorsione.
 */
void print_list(Node* list){
	if(list == NULL) {
		return;
	}
	print_list(list->next);
	printf("%d, ", list->value);
}

/*
 * Libera la memoria occupata dalla lista in modo ricorsivo.
 */
void free_list(Node* list){
	if(list == NULL)
		return;
	free_list(list->next);
	free(list);
	return;
}

int main() {
	Node* head = NULL;	
	head = insert_head(head, 1);
	head = insert_head(head, 2);
	head = insert_head(head, 3);
	print_list(head);
	printf("\n");
	free_list(head);
	return 0;
}

