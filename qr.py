"""Make a printable QR label for the crash cart sheet.

Usage: python3 qr.py SHEET_URL UNIT [OUTPUT.png]
Needs: pip install "qrcode[pil]", a Thai font (default: Loma) and fontconfig.
"""
import subprocess
import sys

import qrcode
from PIL import Image, ImageDraw, ImageFont

if len(sys.argv) not in (3, 4):
    sys.exit(__doc__)
url, unit = sys.argv[1:3]
out = sys.argv[3] if len(sys.argv) == 4 else f"QR_Emergency_{unit}.png"
font_path = subprocess.check_output(["fc-match", "-f", "%{file}", "Loma:bold"], text=True)

code = qrcode.make(url, box_size=14, border=4,
                   error_correction=qrcode.constants.ERROR_CORRECT_M).convert("RGB")
width, height = max(code.width, 800), code.height + 220
image = Image.new("RGB", (width, height), "white")
draw = ImageDraw.Draw(image)


def centered(text, y, size):
    draw.text((width / 2, y), text, font=ImageFont.truetype(font_path, size),
              fill="black", anchor="ma")


centered("ตรวจสอบยารถ Emergency", 30, 44)
centered(f"หน่วยงาน {unit}", 100, 36)
image.paste(code, ((width - code.width) // 2, 150))
centered("สแกนเพื่อดูวันหมดอายุยา", 150 + code.height + 5, 32)
image.save(out)
print(out)
