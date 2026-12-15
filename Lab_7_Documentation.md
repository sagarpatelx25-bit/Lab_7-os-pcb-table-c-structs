# ST5039CMD Lab 7 Notes

Course: ST5039CMD Programming and Operating Systems
Student: Sagar Patel (250415)
Lecturer: Rupak Rajbanshi
Date: 15 December 2026
Files: [PDF Report](ST5039CMD_Lab7_PCB_Report_Sagar_Patel.pdf) | [HTML Version](Lab_7_Documentation.html)

## Process Table Summary

| PID | State | Meaning | Program Counter (`pc`) | Saved CPU Registers | Burst Time |
|---|---|---|---|---|---|
| `101` | `'X'` | Running (on CPU) | `0x4000` | `{10, 20, 30, 40}` | `50` |
| `102` | `'R'` | Ready (in queue) | `0x5000` | `{0, 0, 0, 0}` | `30` |
| `103` | `'W'` | Waiting (I/O) | `0x6000` | `{99, 88, 77, 66}` | `80` |

![OS PCB Architecture Diagram](assets/pcb_architecture_diagram.jpg)

## Alignment Check (`src/pcb_memory_check.c`)
- `offsetof(pid) = 0`, `offsetof(state) = 4`, `offsetof(pc) = 8`, `offsetof(cpu_registers) = 12`, `offsetof(burst_time) = 28`
- Raw field sum: `29 bytes` + compiler padding: `3 bytes` (offsets 5 to 7) = `sizeof(struct PCB) = 32 bytes`
- Total static table: `sizeof(process_table[3]) = 96 bytes`

See [docs/03_verification_questions_qa.md](docs/03_verification_questions_qa.md) for all four answers.

## References
- Arpaci-Dusseau, R.H. & Arpaci-Dusseau, A.C. (2018) *Operating Systems: Three Easy Pieces*. https://pages.cs.wisc.edu/~remzi/OSTEP/
- Emblogic (2025) *Structure Member Alignment and Structure Padding*. https://www.emblogic.com/blog/06/structure-member-alignment-and-structure-padding/
- GNU Project (2026) *Using the GNU Compiler Collection (GCC)*. https://gcc.gnu.org/onlinedocs/gcc.pdf
- Kernighan, B.W. & Ritchie, D.M. (1988) *The C Programming Language*, 2nd edn.
- Linux Kernel Organization (2026) *Linux Kernel Source Documentation (`struct task_struct`)*. https://www.kernel.org/doc/html/latest/
