# Summary: Lab 7 - OS Process Control Block (PCB) Table Using C Structures

Module: ST5039CMD Programming and Operating Systems
Student: Sagar Patel (250415)
Lecturer: Rupak Rajbanshi
Date: 15 December 2026

## What This Lab Covers
Modeling an OS Process Control Block (`struct PCB`) and Process Table (`process_table[3]`) in C, checking compiler struct padding with `offsetof()` and `sizeof()`, and comparing static arrays with the Linux kernel's circular doubly-linked `task_struct` list.

## Process Table Output (`src/pcb_table.c`)

| PID | State | Program Counter | Burst Time | Registers |
|---|---|---|---|---|
| `101` | `'X'` (Running) | `0x4000` | `50` | `{10, 20, 30, 40}` |
| `102` | `'R'` (Ready) | `0x5000` | `30` | `{0, 0, 0, 0}` |
| `103` | `'W'` (Waiting) | `0x6000` | `80` | `{99, 88, 77, 66}` |

## Alignment Check (`src/pcb_memory_check.c`)
- `offsetof(pid) = 0`, `offsetof(state) = 4`, `offsetof(pc) = 8`, `offsetof(cpu_registers) = 12`, `offsetof(burst_time) = 28`
- Raw field sum: `29 bytes` + `3 bytes` padding (offsets 5 to 7) = **`32 bytes`** per PCB (**`96 bytes`** total for `process_table[3]`).

## Extra Companion Programs
- `src/pcb_context_switch.c`: context switch from PID `101` to `102`
- `src/pcb_io_transition.c`: blocking I/O state transition (`'X' -> 'W'`)
- `src/pcb_dynamic_list.c`: circular doubly-linked list model of `task_struct`
- `src/pcb_reordered_padding.c`: aligned (`32B`), reordered (`32B`), and packed (`29B`)
- `src/pcb_scheduler_loop.c`: round-robin loop with quantum `20`

## Key Takeaway
A C `struct` maps naturally to an OS PCB, GCC inserts 3 padding bytes to keep `int` fields 4-byte aligned, and real Linux kernels replace fixed static arrays with dynamically allocated circular doubly-linked `task_struct` lists.
