#include <stdio.h>

struct PCBAligned {
    int pid;
    char state;
    int pc;
    int cpu_registers[4];
    int burst_time;
};

struct PCBReordered {
    int pid;
    int pc;
    int cpu_registers[4];
    int burst_time;
    char state;
};

struct __attribute__((packed)) PCBPacked {
    int pid;
    char state;
    int pc;
    int cpu_registers[4];
    int burst_time;
};

int main(void) {
    printf("sizeof(PCBAligned)   = %zu bytes (3B internal padding)\n", sizeof(struct PCBAligned));
    printf("sizeof(PCBReordered) = %zu bytes (3B trailing padding)\n", sizeof(struct PCBReordered));
    printf("sizeof(PCBPacked)    = %zu bytes (0B padding; unaligned)\n", sizeof(struct PCBPacked));
    return 0;
}
