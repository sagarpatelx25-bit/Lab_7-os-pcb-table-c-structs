# Lab 7: OS Process Control Block (PCB) Table Using C Structures

Module: ST5039CMD Programming and Operating Systems
Student: Sagar Patel (250415)
Lecturer: Rupak Rajbanshi
Date: 15 December 2026

This repo has my C programs, GCC terminal outputs, PCB diagram, notes, and submitted report for Lab 7 (simulating a Process Control Block table using C `struct` arrays and checking struct padding).

## Files and Reports
- PDF report (10 pages): [ST5039CMD_Lab7_PCB_Report_Sagar_Patel.pdf](ST5039CMD_Lab7_PCB_Report_Sagar_Patel.pdf)
- HTML version: [Lab_7_Documentation.html](Lab_7_Documentation.html)
- Markdown notes: [Lab_7_Documentation.md](Lab_7_Documentation.md)

## Quick Summary

| Program | What It Tests | Result |
|---|---|---|
| `src/pcb_table.c` | `struct PCB process_table[3]` | PID `101` (`'X'`, `0x4000`, `50`), PID `102` (`'R'`, `0x5000`, `30`), PID `103` (`'W'`, `0x6000`, `80`) |
| `src/pcb_memory_check.c` | `offsetof()` and `sizeof()` | Raw sum `29B` + `3B` padding = `32B` per PCB (`96B` total) |
| `src/pcb_context_switch.c` | Context switch simulation | Saves PID `101` PC/regs, flips states, loads PID `102` |
| `src/pcb_io_transition.c` | Blocking I/O transition | Moves PID `101` `'X' -> 'W'` and dispatches PID `102` |
| `src/pcb_dynamic_list.c` | Dynamic linked list | Circular doubly-linked task list modeled after Linux `task_struct` |
| `src/pcb_reordered_padding.c` | Field order and packing | Compares aligned (`32B`), reordered (`32B`), and packed (`29B`) |
| `src/pcb_scheduler_loop.c` | Round-robin loop | Steps through burst times with quantum `20` |

## PCB Diagram

![OS PCB Architecture Diagram](assets/pcb_architecture_diagram.jpg)

## Terminal Outputs

### `src/pcb_table.c`
![pcb_table.c Output](assets/screenshots/raw/01_pcb_table.png)

### `src/pcb_memory_check.c`
![pcb_memory_check.c Output](assets/screenshots/raw/02_pcb_memory_check.png)

### `src/pcb_context_switch.c`
![pcb_context_switch.c Output](assets/screenshots/raw/03_pcb_context_switch.png)

### `src/pcb_dynamic_list.c`
![pcb_dynamic_list.c Output](assets/screenshots/raw/04_pcb_dynamic_list.png)

## How to Build and Run

```bash
make all
make run
make clean
```

Helper scripts:

```bash
chmod +x scripts/run_all.sh scripts/verify_alignment.sh scripts/run_scheduler_demo.sh
./scripts/run_all.sh
./scripts/verify_alignment.sh
./scripts/run_scheduler_demo.sh
```

## Notes
- [Lab_7_Documentation.md](Lab_7_Documentation.md)
- [docs/01_pcb_memory_padding.md](docs/01_pcb_memory_padding.md)
- [docs/02_context_switching_and_states.md](docs/02_context_switching_and_states.md)
- [docs/03_verification_questions_qa.md](docs/03_verification_questions_qa.md)
- [docs/04_linux_task_struct_internals.md](docs/04_linux_task_struct_internals.md)
- [docs/05_static_vs_dynamic_table.md](docs/05_static_vs_dynamic_table.md)
- [docs/06_context_switch_timeline.md](docs/06_context_switch_timeline.md)
- [docs/07_cpu_alignment_hardware.md](docs/07_cpu_alignment_hardware.md)
- [docs/08_limitations_and_reflection.md](docs/08_limitations_and_reflection.md)
- [docs/09_references_and_standards.md](docs/09_references_and_standards.md)

## License
MIT License. See [LICENSE](LICENSE).
