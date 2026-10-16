from pathlib import Path
import subprocess
import sys
import fitz

root = Path(__file__).resolve().parents[1]
out = root / 'output' / 'pdf'
out.mkdir(parents=True, exist_ok=True)
preview = root / 'tmp' / 'pdfs'
preview.mkdir(parents=True, exist_ok=True)
chrome = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
for company in (sys.argv[1:] or ['imagineart', 'elevenlabs', 'agoda']):
    target = out / f'abdul-hannan-{company}.pdf'
    subprocess.run([
        chrome, '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
        '--no-first-run', '--disable-extensions',
        f'--user-data-dir={preview / (company + "-chrome")}',
        f'--print-to-pdf={target}',
        (root / 'roles' / f'{company}.html').as_uri(),
    ], capture_output=True, timeout=45, creationflags=subprocess.CREATE_NO_WINDOW, check=True)
    doc = fitz.open(target)
    assert len(doc) == 2, (company, len(doc))
    for i, page in enumerate(doc):
        assert abs(page.rect.width - 595.3) < 2 and abs(page.rect.height - 841.9) < 2
        assert len(page.get_text()) > 300
        page.get_pixmap(matrix=fitz.Matrix(1.25, 1.25)).save(preview / f'{company}-{i+1}.png')
    print(f'{company}: 2 A4 pages, selectable text; {target.stat().st_size} bytes')
