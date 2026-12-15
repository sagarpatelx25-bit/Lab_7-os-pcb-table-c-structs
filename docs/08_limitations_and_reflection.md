# Limitations and Reflection (Lab 7)

## Technical Limitations
1. Fixed 3-element static array (`process_table[3]`) cannot grow on `fork()` (contrasted in `src/pcb_dynamic_list.c`).
2. Simplified 32-bit `int pc` instead of 64-bit `uintptr_t` / `RIP` and the full register set (`RAX-R15`, `RSP`, `RFLAGS`).
3. 3-byte padding overhead inside `struct PCB` (32 B vs 29 B packed).
4. Static initial table in `pcb_table.c` (extended with `src/pcb_scheduler_loop.c` and `src/pcb_io_transition.c`).
