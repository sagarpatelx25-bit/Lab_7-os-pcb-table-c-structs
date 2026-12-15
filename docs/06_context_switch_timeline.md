# Context Switch Timeline (`PID 101 -> PID 102`)

1. Timer interrupt fires (or PID `101` issues blocking I/O).
2. Hardware transitions CPU from User Mode (Ring 3) to Kernel Mode (Ring 0).
3. Kernel saves live `PC` and general-purpose registers of PID `101` into `process_table[0]`.
4. Kernel updates `process_table[0].state` from `'X'` → `'R'` (preemption) or `'W'` (blocking I/O).
5. Scheduler selects PID `102` (`'R'`) and sets `process_table[1].state = 'X'`.
6. Kernel restores `process_table[1].pc` (`0x5000`) and registers into CPU hardware and resumes in User Mode.
