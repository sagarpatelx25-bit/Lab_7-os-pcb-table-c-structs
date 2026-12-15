#include <stdio.h>
#include <stddef.h>

struct PCB {
    int pid;
    char state;
    int pc;
    int cpu_registers[4];
    int burst_time;
};

int main(void) {
    struct PCB process_table[3];

    printf("offsetof(pid)=%zu | state=%zu | pc=%zu | regs=%zu | burst=%zu\n",
           offsetof(struct PCB, pid),
           offsetof(struct PCB, state),
           offsetof(struct PCB, pc),
           offsetof(struct PCB, cpu_registers),
           offsetof(struct PCB, burst_time));
    printf("Raw member sum                 = %zu bytes\n",
           sizeof(int) + sizeof(char) + sizeof(int) + sizeof(int[4]) + sizeof(int));
    printf("Total sizeof(struct PCB)       = %zu bytes\n", sizeof(struct PCB));
    printf("Compiler padding bytes         = %zu bytes\n",
           offsetof(struct PCB, pc) - (offsetof(struct PCB, state) + sizeof(char)));
    printf("Total sizeof(process_table[3]) = %zu bytes\n", sizeof(process_table));
    return 0;
}
