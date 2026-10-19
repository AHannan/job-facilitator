from pathlib import Path
from bs4 import BeautifulSoup
import pymupdf as fitz

root = Path(__file__).resolve().parents[1]
soup = BeautifulSoup((root / 'roles/bending-spoons.html').read_text(encoding='utf-8'), 'html.parser')
for separator in soup.select('span.vsep'):
    separator.string = ' | '
main = soup.select_one('main.sheet')
head = main.select_one('.head-main')
sections = main.find_all('section', recursive=False)
experience = sections[2]
jobs = experience.find_all('div', class_='job', recursive=False)
pages = [str(head) + str(sections[0]) + str(sections[1]) + '<h2>Professional Experience</h2>' + ''.join(map(str, jobs[:2])),
         '<h1>Abdul Hannan</h1><p>Professional experience continued</p>' + ''.join(map(str, jobs[2:])) + ''.join(map(str, sections[3:]))]
css = '''
body {font-family: sans-serif; font-size: 9pt; line-height: 1.15; color: #182431;}
h1 {font-size: 21pt; margin: 0 0 4pt; color: #173b57;}
h2 {font-size: 11pt; color: #173b57; margin: 10pt 0 4pt; border-bottom: 1px solid #adc2cf;}
p {margin: 3pt 0;}
.title {font-size: 12pt; font-weight: bold;}
.tagline {font-size: 9pt; color: #365c73;}
.contact,.links,.relocation {font-size: 8pt;}
.k,.who,.deg {font-weight: bold;}
.when,.where {font-size: 8pt; color: #465664;}
.job {margin-top: 8pt;}
.project-sub {font-weight: bold; margin-top: 5pt;}
.tech {font-size: 8pt; color: #465664;}
ul {margin: 3pt 0; padding-left: 13pt;}
li {margin: 2pt 0;}
a {color: #173b57; text-decoration: none;}
'''
target = root / 'output/pdf/abdul-hannan-bending-spoons.pdf'
writer = fitz.DocumentWriter(str(target))
for n, html in enumerate(pages, 1):
    story = fitz.Story(html=html, user_css=css)
    dev = writer.begin_page(fitz.paper_rect('a4'))
    more, filled = story.place(fitz.Rect(37, 32, 558, 810))
    assert not more, f'Page {n} overflow'
    story.draw(dev)
    writer.end_page()
writer.close()
doc = fitz.open(target)
assert len(doc) == 2
for i, page in enumerate(doc):
    assert len(page.get_text()) > 500
    page.get_pixmap(matrix=fitz.Matrix(1.25,1.25)).save(root / f'tmp/pdfs/bending-spoons-{i+1}.png')
print(f'{target}: {len(doc)} A4 pages, selectable text, {target.stat().st_size} bytes')
