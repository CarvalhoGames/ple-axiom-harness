import csv
import json
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parent.parent
NOTES = ROOT / "notes"
OUT_DIR = Path(r"C:\Arquivos_Harness")
OUT_DIR.mkdir(parents=True, exist_ok=True)
OUT_PDF = OUT_DIR / "validacao_ple_axiom_harness.pdf"

telemetry = json.loads((NOTES / "telemetry_sim.json").read_text(encoding="utf-8"))
ablations = json.loads((NOTES / "ablations_sim.json").read_text(encoding="utf-8"))
csv_rows = list(csv.DictReader((NOTES / "ablations_sim.csv").open(encoding="utf-8")))

c = canvas.Canvas(str(OUT_PDF), pagesize=A4)
_, height = A4
y = height - 2 * cm

def line(text, size=10, bold=False, gap=14):
    global y
    if y < 2 * cm:
        c.showPage()
        y = height - 2 * cm
    c.setFont("Helvetica-Bold" if bold else "Helvetica", size)
    c.drawString(2 * cm, y, text[:110])
    y -= gap

line("PLE Axiom Harness (v1.0) - Validation Report", size=15, bold=True, gap=22)
line("Repository: CarvalhoGames/ple-axiom-harness (main)", size=10, gap=14)
line("Environment: Windows / Python 3.13.3 (.venv)", size=10, gap=20)

line("1. Telemetry Snapshot (notes/telemetry_sim.json)", size=12, bold=True, gap=16)
line(f"Records present in JSON: {len(telemetry)} (reconciled subset; not an unannotated 6/6)", gap=14)
for i, item in enumerate(telemetry, start=1):
    line(
        f"  #{i}: model={item.get('model')} | live_api={item.get('live_api')} | "
        f"accepted={item.get('accepted')} | attempts={item.get('attempts')} | "
        f"patches={item.get('patches_applied')}",
        size=9,
        gap=13,
    )

y -= 8
line("2. Ablation Summary (notes/ablations_sim.json & .csv)", size=12, bold=True, gap=16)
line(f"CSV rows loaded: {len(csv_rows)}", size=9, gap=13)
for row in ablations:
    line(
        f"  {row.get('config')}: {row.get('accepted')}/{row.get('total_tasks')} "
        f"({row.get('score_pct')}%) | attempts={row.get('total_attempts')} | "
        f"patches={row.get('total_patches')} | chars={row.get('total_chars')}",
        size=9,
        gap=13,
    )

y -= 8
line("3. Case Notes & Known Limitations", size=12, bold=True, gap=16)
line("- Violations: AX-01-NO-NEG-PHYSICAL in telemetry_sim.json (accepted=True after retry/patch).", size=9, gap=13)
line("- Q4: JSON records attempts=2, patches_applied=2 (reconciled vs. 1/0 editorial note).", size=9, gap=13)
line("- Q5: bending moment sign mismatch (50.00 kN*m vs. -50.00 kN*m; confirm sign).", size=9, gap=13)
line("- Live API: live_api=True blocked (HTTP 402 / UnicodeEncodeError); no live JSON.", size=9, gap=13)

c.save()
print(f"PDF generated: {OUT_PDF} ({OUT_PDF.stat().st_size} bytes)")