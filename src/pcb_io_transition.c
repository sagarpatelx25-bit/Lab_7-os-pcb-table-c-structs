#include <stdio.h>

struct PCB {
    int pid;
    char state;
    int pc;
    int burst_time;
};

int main(void) {
    struct PCB table[3] = {
        {101, 'X', 0x4000, 50},
        {102, 'R', 0x5000, 30},
        {103, 'W', 0x6000, 80}
    };

    printf("PID 101 requests blocking disk I/O...\n");
    table[0].state = 'W';

    int next = -1;
    for (int i = 0; i < 3; i++) {
        if (table[i].state == 'R') {
            next = i;
            break;
        }
    }

    if (next >= 0) {
        table[next].state = 'X';
        printf("Dispatched PID %d (PC 0x%X, burst %d)\n",
               table[next].pid, table[next].pc, table[next].burst_time);
    }

    printf("\nUpdated States:\n");
    for (int i = 0; i < 3; i++) {
        printf("  PID %d -> '%c'\n", table[i].pid, table[i].state);
    }
    return 0;
}
