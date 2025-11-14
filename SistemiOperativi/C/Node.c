#include<stdio.h>

typedef struct {
    int value;
    struct Node* next;
} Node;

int insert_head();
int print_list;
int free_list;

int main() {
    Node *head = NULL;
    
    insert_head(head, 1);
    insert_head(head, 2);
    insert_head(head, 3);
}