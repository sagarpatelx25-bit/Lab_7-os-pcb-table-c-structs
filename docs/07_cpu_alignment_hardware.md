# CPU Word Alignment & Hardware Memory Bus Efficiency

- Modern x86-64 CPUs read memory in naturally aligned 4-byte / 8-byte words and 64-byte cache lines.
- Placing a 4-byte `int pc` at byte offset `5` (unaligned) can span two word reads or even cross a cache line boundary, incurring extra cycles.
- Moving `char state` to the end (`PCBReordered`) still keeps total size `32 B` because trailing padding preserves alignment inside arrays `process_table[3]`.
- `__attribute__((packed))` reduces size to `29 B` at the cost of unaligned reads (`src/pcb_reordered_padding.c`).
