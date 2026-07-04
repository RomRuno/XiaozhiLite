import os
import re
from pathlib import Path

FIRMWARE_DIR = Path("firmware")
REPORT_DIR = Path("report")

REPORT_DIR.mkdir(exist_ok=True)

PATTERNS = {
    "URLs": rb"https?://[^\x00\"' <>\r\n]+",
    "WebSocket": rb"wss?://[^\x00\"' <>\r\n]+",
    "MQTT": rb"[A-Za-z0-9.-]*mqtt[A-Za-z0-9./:_-]*",
    "JSON": rb"\{[ -~]{5,200}\}",
    "OTA": rb"[A-Za-z0-9./:_-]*ota[A-Za-z0-9./:_-]*",
}

def extract_ascii(data):
    return re.findall(rb"[ -~]{6,}", data)

for fw in FIRMWARE_DIR.glob("*.bin"):
    print(f"Анализируется {fw.name}")

    data = fw.read_bytes()

    report = []

    report.append(f"Файл: {fw.name}")
    report.append(f"Размер: {len(data)} байт")
    report.append("")

    report.append("========== ASCII ==========")

    strings = extract_ascii(data)

    for s in strings:
        report.append(s.decode(errors="ignore"))

    report.append("")
    report.append("========== PATTERNS ==========")

    for name, pattern in PATTERNS.items():

        report.append("")
        report.append(f"[{name}]")

        found = set(re.findall(pattern, data))

        for item in sorted(found):
            try:
                report.append(item.decode())
            except:
                pass

    out = REPORT_DIR / (fw.stem + "_report.txt")
    out.write_text("\n".join(report), encoding="utf8")

    print("Отчет сохранен:", out)

print("Готово.")