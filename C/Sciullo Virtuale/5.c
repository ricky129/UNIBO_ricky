#include<stdio.h>
#include<stdlib.h>

typedef struct Node {
	int value;
	struct Node* next;	
} Node;

Node* insert_head(Node* head, int value){
	Node* tmp = malloc(sizeof(Node));
	tmp->value = value;
	tmp->next = head;
	return tmp;
}

void print_list(Node* list){
	if(list == NULL) {
		return;
	}
	print_list(list->next);
	printf("%d, ", list->value);
}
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

