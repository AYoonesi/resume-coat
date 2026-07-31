import os

from pathlib import Path
from weasyprint import HTML

base_dir = Path(__file__).parent
html_file = base_dir / "sample.html"
output_path = base_dir / "Alireza_Yoonesi_Resume.pdf"

# Read file contents as string
html_content = html_file.read_text(encoding="utf-8")

# Pass string content to HTML()
HTML(string=html_content, base_url=str(base_dir)).write_pdf(output_path)
print(f"Generated PDF at: {output_path}")