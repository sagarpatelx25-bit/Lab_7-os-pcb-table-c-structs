#!/usr/bin/env bash
set -euo pipefail
for f in pcb_memory_check pcb_reordered_padding; do
    gcc -Wall -Wextra -std=c11 "src/${f}.c" -o "/tmp/lab7_${f}"
    echo "=== ${f} ==="
    "/tmp/lab7_${f}"
done
