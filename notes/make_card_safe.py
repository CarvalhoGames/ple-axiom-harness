from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W, H = 1120, 560
img = Image.new("RGB", (W, H), "#0F172A")
d = ImageDraw.Draw(img)
d.rectangle([0, 0, 16, H], fill="#38BDF8")

def gf(s, b=False):
    paths = (
        [r"C:\Windows\Fonts\segoeuib.ttf", r"C:\Windows\Fonts\arialbd.ttf"]
        if b
        else [r"C:\Windows\Fonts\segoeui.ttf", r"C:\Windows\Fonts\arial.ttf"]
    )
    for p in paths:
        if Path(p).exists():
            return ImageFont.truetype(p, s)
    return ImageFont.load_default()

d.text((290, 95), "PLE AXIOM", fill="#F8FAFC", font=gf(86, True))
d.text((290, 200), "AX-01-AX-03", fill="#38BDF8", font=gf(44, True))
d.rounded_rectangle([290, 280, 830, 370], radius=16, fill="#064E3B", outline="#34D399", width=4)
d.text((345, 303), "29/29 mock_model", fill="#F8FAFC", font=gf(40, True))
d.text((290, 410), "Live telemetry pending", fill="#94A3B8", font=gf(30))

out = Path(r"C:\ple_harness\notes\card_safe_1120x560.png")
out.parent.mkdir(parents=True, exist_ok=True)
img.save(out)
print("Salvo em:", out)