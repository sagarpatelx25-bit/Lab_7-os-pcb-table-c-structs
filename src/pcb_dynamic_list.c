#include <stdio.h>
#include <stdlib.h>

struct TaskNode {
    int pid;
    char state;
    int pc;
    int burst_time;
    struct TaskNode *prev;
    struct TaskNode *next;
};

static struct TaskNode *create_task(int pid, char state, int pc, int burst) {
    struct TaskNode *n = (struct TaskNode *)malloc(sizeof(struct TaskNode));
    if (!n) {
        return NULL;
    }
    n->pid = pid;
    n->state = state;
    n->pc = pc;
    n->burst_time = burst;
    n->prev = n->next = n;
    return n;
}

static void insert_tail(struct TaskNode *head, struct TaskNode *node) {
    struct TaskNode *tail = head->prev;
    node->next = head;
    node->prev = tail;
    tail->next = node;
    head->prev = node;
}

int main(void) {
    struct TaskNode *init = create_task(0, 'R', 0x1000, 0);
    if (!init) {
        return 1;
    }

    insert_tail(init, create_task(101, 'X', 0x4000, 50));
    insert_tail(init, create_task(102, 'R', 0x5000, 30));
    insert_tail(init, create_task(103, 'W', 0x6000, 80));

    printf("--- Circular Doubly-Linked Task List (task_struct model) ---\n");
    struct TaskNode *cur = init;
    do {
        printf("PID %-3d | '%c' | 0x%-4X | burst=%d\n",
               cur->pid, cur->state, cur->pc, cur->burst_time);
        cur = cur->next;
    } while (cur != init);

    /* Free all dynamically allocated nodes */
    cur = init->next;
    while (cur != init) {
        struct TaskNode *nxt = cur->next;
        free(cur);
        cur = nxt;
    }
    free(init);
    return 0;
}
