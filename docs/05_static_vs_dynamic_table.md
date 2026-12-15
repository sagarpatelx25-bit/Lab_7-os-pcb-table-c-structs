# Static Array vs. Dynamic Circular Doubly-Linked Process Table

| Criterion | Static Array (`process_table[3]`) | Dynamic Doubly-Linked List (`task_struct`) |
|---|---|---|
| **Capacity** | Fixed at compile time (`max 3`) | Scales dynamically to thousands of processes |
| **Memory Allocation** | Contiguous Stack block (`96 B`) | Kernel slab allocator (`O(1)` alloc/free) |
| **`fork()` Insertion** | Fails once full | `O(1)` tail pointer link update |
| **Exit / Removal** | Leaves fragmented empty slot | `O(1)` unlink via `prev`/`next` pointers |
| **PID Lookup** | `O(n)` scan | Fast hash table / XArray (`O(1)` avg) |
