#include <stdio.h>

struct PCB {
    int pid;
    char state;
    int pc;
    int cpu_registers[4];
    int burst_time;
};

static void print_pcb(const char *tag, const struct PCB *p) {
    printf("[%s] PID=%d | state='%c' | PC=0x%X | regs={%d,%d,%d,%d} | burst=%d\n",
           tag, p->pid, p->state, p->pc,
           p->cpu_registers[0], p->cpu_registers[1],
           p->cpu_registers[2], p->cpu_registers[3],
           p->burst_time);
}

int main(void) {
    struct PCB table[3] = {
        {101, 'X', 0x4000, {10, 20, 30, 40}, 50},
        {102, 'R', 0x5000, {0, 0, 0, 0}, 30},
        {103, 'W', 0x6000, {99, 88, 77, 66}, 80}
    };

    printf("--- Before Context Switch ---\n");
    print_pcb("CPU", &table[0]);
    print_pcb("RDY", &table[1]);

    /* 4-step context switch: PID 101 -> PID 102 */
    table[0].pc += 4;
    table[0].cpu_registers[0] += 1;
    table[0].state = 'R';
    table[1].state = 'X';

    printf("\n--- After Context Switch (101 -> 102) ---\n");
    print_pcb("RDY", &table[0]);
    print_pcb("CPU", &table[1]);
    return 0;
}
