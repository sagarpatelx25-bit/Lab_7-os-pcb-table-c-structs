# Theory 2: Context Switching, State Transitions & Linux `task_struct`

## 1. Context Switching (`PID 101 -> PID 102`)
1. Suspend PID `101` (`'X'`) and save its live Program Counter (`0x4000` / next instruction) and CPU registers (`{10, 20, 30, 40}`) into `process_table[0]`.
2. Update `process_table[0].state` from `'X'` (Running) to `'R'` (Ready) or `'W'` (Waiting).
3. Update `process_table[1].state` from `'R'` (Ready) to `'X'` (Running).
4. Load `process_table[1].pc` (`0x5000`) and `cpu_registers` (`{0, 0, 0, 0}`) into hardware CPU registers so PID `102` resumes execution.

## 2. Blocking I/O State Transition
If PID `101` requests disk I/O, keeping it on the CPU would waste millions of cycles. The kernel flips `process_table[0].state` from `'X'` → `'W'` (Waiting/Blocked) and dispatches **PID `102`** (`'R'`, PC `0x5000`, burst `30`) next. PID `103` is skipped because it is already waiting (`'W'`).

## 3. Static Array vs. Real Linux Kernel `task_struct`
- Fixed static arrays (`process_table[3]`) impose a hard ceiling (failing `fork()` when full), waste RAM when under-utilized, and fragment on exit.
- The Linux kernel dynamically allocates `struct task_struct` nodes via its slab allocator and links them in a **circular doubly-linked list** (`struct list_head tasks`) for `O(1)` insertion/removal alongside hash/XArray PID lookups.
