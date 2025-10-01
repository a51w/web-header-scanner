import json

# โหลดผลลัพธ์จาก results.json
with open("results.json", "r", encoding="utf-8") as f:
    results = json.load(f)

# เริ่มสร้าง HTML
html_content = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Web Security Header Scan Report</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 20px; }
        h1 { color: #333; }
        table { border-collapse: collapse; width: 100%; margin-top: 20px; }
        th, td { border: 1px solid #ccc; padding: 8px; text-align: left; }
        th { background-color: #f2f2f2; }
        .missing { color: red; font-weight: bold; }
        .ok { color: green; font-weight: bold; }
    </style>
</head>
<body>
    <h1>Web Security Header Scan Report</h1>
    <table>
        <tr>
            <th>URL</th>
            <th>Status</th>
            <th>Missing Headers</th>
            <th>Present Headers</th>
        </tr>
"""

for entry in results:
    url = entry.get("url", "")
    status = entry.get("status", "")
    missing = entry.get("missing_headers", [])
    present = entry.get("present_headers", [])

    html_content += f"""
        <tr>
            <td>{url}</td>
            <td>{status}</td>
            <td class="missing">{', '.join(missing) if missing else 'None'}</td>
            <td class="ok">{', '.join(present) if present else 'None'}</td>
        </tr>
    """

html_content += """
    </table>
</body>
</html>
"""

# เขียนผลออกเป็นไฟล์ HTML
with open("report.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print("Report generated: report.html")
# report_gen.py