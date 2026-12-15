# `struct PCB` Memory Layout and Padding

Raw sum of fields inside `struct PCB`:
`int pid (4B) + char state (1B) + int pc (4B) + int cpu_registers[4] (16B) + int burst_time (4B) = 29 bytes`.

On x86-64 Linux, every 4-byte `int` needs 4-byte alignment, so GCC inserts 3 padding bytes at offsets 5 to 7:

| Struct Member | Data Type | Offset (Bytes) | Byte Range | Size | Alignment Role |
|---|---|---|---|---|---|
| `pid` | `int` | `0` | `0 - 3` | `4 B` | 4-byte aligned start |
| `state` | `char` | `4` | `4` | `1 B` | 1-byte aligned |
| `[Compiler Padding]` | hidden | `5` | `5 - 7` | `3 B` | Aligns `pc` to multiple of 4 |
| `pc` | `int` | `8` | `8 - 11` | `4 B` | 4-byte aligned word |
| `cpu_registers[4]` | `int[4]` | `12` | `12 - 27` | `16 B` | `4 * 4B` aligned words |
| `burst_time` | `int` | `28` | `28 - 31` | `4 B` | Ends cleanly at `32B` boundary |

- `sizeof(struct PCB) == 32 bytes`
- `sizeof(process_table[3]) == 96 bytes` contiguously on the stack.
