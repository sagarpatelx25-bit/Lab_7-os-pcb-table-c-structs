#!/usr/bin/env python3
import os
import subprocess
from PIL import Image, ImageDraw, ImageFont

FONT_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
FONT_SIZE = 20
font = ImageFont.truetype(FONT_PATH, FONT_SIZE)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_DIR = os.path.join(BASE_DIR, "src")
OUT_DIR = os.path.join(BASE_DIR, "assets", "screenshots", "raw")
TMP_BIN = "/tmp/st5039_lab7_bins"
os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(TMP_BIN, exist_ok=True)

PROMPT = "root@ec34d732f510:/#"
BG_COLOR = (12, 12, 12)
TEXT_COLOR = (215, 215, 215)
LINE_HEIGHT = 28
PAD_X = 18
PAD_TOP = 16
PAD_BOTTOM = 20


def render_terminal(lines, out_path, width=1468):
    total_h = PAD_TOP + len(lines) * LINE_HEIGHT + PAD_BOTTOM
    img = Image.new("RGB", (width, total_h), color=BG_COLOR)
    draw = ImageDraw.Draw(img)
    y = PAD_TOP
    for line in lines:
        draw.text((PAD_X, y), line, font=font, fill=TEXT_COLOR)
        y += LINE_HEIGHT
    img.save(out_path, "PNG")
    print(f"Saved: {out_path} ({width}x{total_h})")


def make_shot(name, out_filename):
    src = os.path.join(SRC_DIR, f"{name}.c")
    bin_path = os.path.join(TMP_BIN, name)
    subprocess.run(["gcc", "-Wall", "-Wextra", src, "-o", bin_path], check=True)
    with open(src, "r", encoding="utf-8") as f:
        code_lines = f.read().rstrip("\n").splitlines()
    res = subprocess.run([bin_path], capture_output=True, text=True, check=True)
    lines = [f"{PROMPT} cat {name}.c"]
    lines.extend(code_lines)
    lines.append(f"{PROMPT} gcc {name}.c -o {name}")
    lines.append(f"{PROMPT} ./{name}")
    lines.extend(res.stdout.splitlines())
    lines.append(f"{PROMPT} ")
    render_terminal(lines, os.path.join(OUT_DIR, out_filename))


make_shot("pcb_table", "01_pcb_table.png")
make_shot("pcb_memory_check", "02_pcb_memory_check.png")
make_shot("pcb_context_switch", "03_pcb_context_switch.png")
make_shot("pcb_dynamic_list", "04_pcb_dynamic_list.png")
