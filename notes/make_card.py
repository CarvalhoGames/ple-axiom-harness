from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W, H = 560, 280
img = Image.new("RGB", (W, H), "#0F172A")
draw = ImageDraw.Draw(img)

for x in range(0, W, 28):
    draw.line([(x, 0), (x, H)], fill="#1E293B", width=1)
for y in range(0, H, 28):
    draw.line([(0, y), (W, y)], fill="#1E293B", width=1)

draw.rectangle([0, 0, 8, H], fill="#38BDF8")

def get_font(size, bold=False):
    candidates = [
        "C:\\Windows\\Fonts\\segoeuib.ttf" if bold else "C:\\Windows\\Fonts\\segoeui.ttf",
        "C:\\Windows\\Fonts\\arialbd.ttf" if bold else "C:\\Windows\\Fonts\\arial.ttf",
    ]
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()

f_title = get_font(34, bold=True)
f_sub = get_font(15, bold=False)
f_box = get_font(13, bold=True)
f_note = get_font(11, bold=False)

draw.text((28, 30), "PLE Axiom Harness", fill="#F8FAFC", font=f_title)
draw.text((28, 76), "Deterministic Guardrails  AX-01-AX-03  Gemini 3.8 Flash", fill="#38BDF8", font=f_sub)

boxes = [
    (28, 128, 172, 188, "Prompt / Task", "#1E293B", "#94A3B8"),
    (208, 128, 352, 188, "AxiomEngine\nAX-01 to AX-03", "#0C4A6E", "#38BDF8"),
    (388, 128, 532, 188, "Verified Output\n+ Patch Loop", "#064E3B", "#34D399"),
]

for x1, y1, x2, y2, label, fill, border in boxes:
    draw.rounded_rectangle([x1, y1, x2, y2], radius=8, fill=fill, outline=border, width=2)
    bbox = draw.multiline_textbbox((0, 0), label, font=f_box, align="center")
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    draw.multiline_text(
        (x1 + (x2 - x1 - tw) / 2, y1 + (y2 - y1 - th) / 2),
        label, fill="#F8FAFC", font=f_box, align="center"
    )

for x_start in (176, 356):
    draw.line([(x_start, 158), (x_start + 26, 158)], fill="#94A3B8", width=2)
    draw.polygon([(x_start + 28, 158), (x_start + 20, 153), (x_start + 20, 163)], fill="#94A3B8")

draw.text((28, 224), "Dev validation: 29/29 tasks (mock_model)  Live model telemetry pending", fill="#94A3B8", font=f_note)

out_dir = Path(r"C:\ple_harness\notes")
out_dir.mkdir(parents=True, exist_ok=True)
out = out_dir / "card_560x280.png"
img.save(out)
print("Salvo em:", out)