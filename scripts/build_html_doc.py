import base64
import os

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def b64(rel_path, mime="image/png"):
    with open(os.path.join(base_dir, rel_path), "rb") as f:
        return f"data:{mime};base64," + base64.b64encode(f.read()).decode("utf-8")


diag = b64("assets/pcb_architecture_diagram.jpg", "image/jpeg")
i1 = b64("assets/screenshots/raw/01_pcb_table.png")
i2 = b64("assets/screenshots/raw/02_pcb_memory_check.png")
i3 = b64("assets/screenshots/raw/03_pcb_context_switch.png")
i4 = b64("assets/screenshots/raw/04_pcb_dynamic_list.png")

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Lab 7: OS Process Control Block (PCB) Table Using C Structures</title>
<style>
  body {{ font-family: Arial, sans-serif; color: #222; background: #fff; max-width: 900px; margin: 32px auto; padding: 0 24px; line-height: 1.6; }}
  h1 {{ font-size: 1.8rem; border-bottom: 2px solid #222; padding-bottom: 8px; }}
  h2 {{ font-size: 1.3rem; border-bottom: 1px solid #ccc; padding-bottom: 5px; margin-top: 28px; }}
  h3 {{ font-size: 1.05rem; margin-top: 20px; }}
  code {{ font-family: Consolas, monospace; background: #f2f2f2; padding: 1px 4px; border-radius: 3px; }}
  table {{ width: 100%; border-collapse: collapse; margin: 16px 0; font-size: 14px; }}
  th, td {{ border: 1px solid #ccc; padding: 8px 10px; text-align: left; }}
  th {{ background: #f5f5f5; }}
  img {{ max-width: 100%; border: 1px solid #333; margin: 10px 0; background: #0c0c0c; }}
  .box {{ background: #f8f8f8; border: 1px solid #ddd; padding: 12px 16px; margin: 18px 0; }}
  @media print {{ body {{ max-width: 100%; margin: 0; padding: 14px; }} img {{ break-inside: avoid; }} }}
</style>
</head>
<body>
<h1>Lab 7: OS Process Control Block (PCB) Table Using C Structures</h1>
<p><strong>Module:</strong> ST5039CMD Programming and Operating Systems | <strong>Student:</strong> Sagar Patel (250415) | <strong>Lecturer:</strong> Rupak Rajbanshi | <strong>Date:</strong> 15 December 2026</p>
<div class="box">
  <h2 style="margin-top:0;border:none;padding:0;">Process Table Summary</h2>
  <table>
    <thead><tr><th>PID</th><th>State</th><th>PC</th><th>Registers</th><th>Burst</th><th>Array Slot</th></tr></thead>
    <tbody>
      <tr><td>101</td><td><code>'X'</code> (Running)</td><td><code>0x4000</code></td><td><code>{{10,20,30,40}}</code></td><td>50</td><td><code>process_table[0]</code> (bytes 0 to 31)</td></tr>
      <tr><td>102</td><td><code>'R'</code> (Ready)</td><td><code>0x5000</code></td><td><code>{{0,0,0,0}}</code></td><td>30</td><td><code>process_table[1]</code> (bytes 32 to 63)</td></tr>
      <tr><td>103</td><td><code>'W'</code> (Waiting)</td><td><code>0x6000</code></td><td><code>{{99,88,77,66}}</code></td><td>80</td><td><code>process_table[2]</code> (bytes 64 to 95)</td></tr>
    </tbody>
  </table>
  <p style="margin-bottom:0;"><strong>Alignment Check:</strong> 29 B fields + 3 B compiler padding (offsets 5 to 7) = <strong>32 B</strong> per <code>struct PCB</code> (<strong>96 B</strong> total).</p>
</div>
<h2>OS PCB Diagram</h2>
<img src="{diag}" alt="OS PCB Architecture Diagram" style="background:#fff;">
<h2>Terminal Outputs</h2>
<h3>pcb_table.c</h3><img src="{i1}" alt="pcb_table.c">
<h3>pcb_memory_check.c</h3><img src="{i2}" alt="pcb_memory_check.c">
<h3>pcb_context_switch.c</h3><img src="{i3}" alt="pcb_context_switch.c">
<h3>pcb_dynamic_list.c</h3><img src="{i4}" alt="pcb_dynamic_list.c">
</body></html>
"""

out_path = os.path.join(base_dir, "Lab_7_Documentation.html")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(html)
print(f"Generated {out_path} ({os.path.getsize(out_path):,} bytes)")
