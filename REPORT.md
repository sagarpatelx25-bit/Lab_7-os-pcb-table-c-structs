# Lab 7 Report: OS Process Control Block (PCB) Table Using C Structures

Module: ST5039CMD Programming and Operating Systems
Student: Sagar Patel (250415)
Lecturer: Rupak Rajbanshi
Date: 15 December 2026
Related Files: [README.md](README.md) | [ST5039CMD_Lab7_PCB_Report_Sagar_Patel.pdf](ST5039CMD_Lab7_PCB_Report_Sagar_Patel.pdf) | [Lab_7_Documentation.html](Lab_7_Documentation.html)

## 1. Introduction and Objectives
Operating systems track every active process with a Process Control Block (PCB) holding its PID, execution state, Program Counter, saved CPU registers, and scheduling details. In this lab, `struct PCB process_table[3]` simulates an OS Process Table, and `pcb_memory_check.c` checks exact byte offsets and padding.

## 2. Procedure and Observations
- **`pcb_table.c`**: Printed PID `101` (`'X'`, `0x4000`, burst `50`), PID `102` (`'R'`, `0x5000`, burst `30`), and PID `103` (`'W'`, `0x6000`, burst `80`).
- **`pcb_memory_check.c`**: Confirmed `offsetof(pid)=0`, `state=4`, `pc=8`, `regs=12`, `burst=28`. Because `int` requires 4-byte alignment, GCC adds 3 padding bytes at offsets 5 to 7, making `sizeof(struct PCB) = 32` bytes and `sizeof(process_table[3]) = 96` bytes.
- **Context Switching (Q2)**: Switching from PID `101` to `102` saves `101`'s live PC and registers into `process_table[0]`, sets its state to `'R'` or `'W'`, flips `102` to `'X'`, and loads `102`'s PC (`0x5000`) and registers into the CPU.
- **Blocking I/O (Q3)**: If PID `101` waits on disk I/O, it moves `'X' -> 'W'` and the scheduler picks PID `102` (`'R'`). PID `103` stays waiting (`'W'`).
- **Static Array vs `task_struct` (Q4)**: Static arrays have a fixed ceiling and fragment on exit. Linux dynamically allocates `struct task_struct` from a slab cache and links all tasks in a circular doubly-linked list (`struct list_head tasks`) for `O(1)` insert and remove.

Full answers are in [docs/03_verification_questions_qa.md](docs/03_verification_questions_qa.md). Terminal captures and the PCB diagram are in `assets/`.

## 3. Limitations and Notes
- Baseline `pcb_table.c` uses a fixed 3-element array, simplified 32-bit `int pc`, and static initial states.
- Companion programs (`pcb_dynamic_list.c`, `pcb_context_switch.c`, `pcb_io_transition.c`, `pcb_scheduler_loop.c`, `pcb_reordered_padding.c`) extend those concepts.

## 4. Conclusion
Lab 7 linked Lecture 8 struct alignment rules directly with OS kernel process management, proving 32-byte word alignment empirically and showing why real operating systems rely on dynamic linked `task_struct` lists.

## 5. References
- Arpaci-Dusseau, R.H. & Arpaci-Dusseau, A.C. (2018) *Operating Systems: Three Easy Pieces*. https://pages.cs.wisc.edu/~remzi/OSTEP/
- Emblogic (2025) *Structure Member Alignment and Structure Padding*. https://www.emblogic.com/blog/06/structure-member-alignment-and-structure-padding/
- GNU Project (2026) *Using the GNU Compiler Collection (GCC)*. https://gcc.gnu.org/onlinedocs/gcc.pdf
- Kernighan, B.W. & Ritchie, D.M. (1988) *The C Programming Language*, 2nd edn.
- Linux Kernel Organization (2026) *Linux Kernel Source Documentation (`struct task_struct`)*. https://www.kernel.org/doc/html/latest/
