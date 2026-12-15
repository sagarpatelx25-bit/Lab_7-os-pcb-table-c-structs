#!/usr/bin/env bash
set -euo pipefail

make all

echo "============================================"
echo "  ST5039CMD Lab 7: OS PCB Table in C Structs"
echo "============================================"
echo ""
echo "[RUN] ./bin/pcb_table"
./bin/pcb_table
echo ""
echo "[RUN] ./bin/pcb_memory_check"
./bin/pcb_memory_check
