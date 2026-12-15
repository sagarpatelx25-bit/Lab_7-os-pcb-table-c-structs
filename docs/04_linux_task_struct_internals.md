# Linux `struct task_struct` Internals

The Linux kernel tracks every process/thread via `struct task_struct` (defined in `<linux/sched.h>`), allocated dynamically from the `task_struct_cachep` slab cache:
- **`pid_t pid` / `tgid`**: Unique thread and thread-group identifiers.
- **`__state`**: Task state flags (`TASK_RUNNING`, `TASK_INTERRUPTIBLE`, `TASK_UNINTERRUPTIBLE`).
- **`struct list_head tasks`**: Circular doubly-linked list connecting every active task (`O(1)` insert/delete).
- **`struct thread_struct thread`**: Saved CPU registers (`RSP`, `RIP`, segment selectors, FPU state).
- **`struct mm_struct *mm`**: Pointer to virtual memory descriptors (`.text`, `.data`, `.bss`, heap, stack).
