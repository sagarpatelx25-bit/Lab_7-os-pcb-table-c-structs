#include <stdio.h>

struct PCB {
    int pid;
    char state;
    int burst_time;
};

int main(void) {
    struct PCB q[3] = {
        {101, 'R', 50},
        {102, 'R', 30},
        {103, 'R', 80}
    };
    const int quantum = 20;
    int remaining = 3;

    printf("--- Round-Robin PCB Scheduler (quantum=%d) ---\n", quantum);
    for (int tick = 1; remaining > 0; tick++) {
        for (int i = 0; i < 3; i++) {
            if (q[i].burst_time <= 0) {
                continue;
            }
            q[i].state = 'X';
            int slice = q[i].burst_time < quantum ? q[i].burst_time : quantum;
            q[i].burst_time -= slice;
            printf("Cycle %d: PID %d ran %d units (left=%d)\n", tick, q[i].pid, slice, q[i].burst_time);
            if (q[i].burst_time == 0) {
                q[i].state = 'T';
                remaining--;
                printf("         PID %d terminated ('T')\n", q[i].pid);
            } else {
                q[i].state = 'R';
            }
        }
    }
    return 0;
}
