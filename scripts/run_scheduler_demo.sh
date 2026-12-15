#!/usr/bin/env bash
set -euo pipefail
for f in pcb_context_switch pcb_io_transition pcb_dynamic_list pcb_scheduler_loop; do
    gcc -Wall -Wextra -std=c11 "src/${f}.c" -o "/tmp/lab7_${f}"
    echo "=== ${f} ==="
    "/tmp/lab7_${f}"
done
