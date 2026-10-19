from pathlib import Path
import re
root = Path(__file__).resolve().parents[1]
state = 'Mollie CURRENT Oct19: AWAITING USER. Tailored roles/mollie.html and output/pdf/abdul-hannan-mollie.pdf ready; exactly2A4 selectable, both pages visually reviewed. Native print/toolbar unverified. Await Mollie/Ashby-specific CV/contact/location/sponsorship disclosure approval and yearly gross salary (Negotiable proposed). No data entered/uploaded/submitted. Tab1350339946 handoff. Owner codex-mollie-20261019-h78e, key mollie|32a7c7bb-00c6-4a15-b114-65ad1025fbc7; reservation persists. Details applications/2026-10-19-mollie.md. Counts35,target32/52 unchanged.'
for name in ['AGENTS.md','applications/2026-10-19-java-expanded-opportunities.md']:
    p = root/name
    s = p.read_text(encoding='utf-8')
    s += '\n\n' + state + '\n'
    p.write_text(s, encoding='utf-8')
p = root/'COMPANIES.md'
s = p.read_text(encoding='utf-8').replace('Application preparing, no data disclosed', 'Awaiting Mollie/Ashby disclosure approval and salary; PDF2A4 reviewed, no data disclosed')
p.write_text(s, encoding='utf-8')
# Only resolved Celonis images exist in the sweep, apart from the open Mollie renders.
resolved = [root/'output/applications'/n for n in ['celonis-prepared.png','celonis-submitted.png','celonis-verification.png']]
resolved += [root/'tmp/pdfs'/n for n in ['celonis-1.png','celonis-2.png']]
for folder in [root/'output/applications',root/'tmp/pdfs']:
    print('Sweep:', [p.name for p in folder.iterdir() if p.is_file() and p.suffix.lower() in ['.png','.jpg','.jpeg']])
# Replace stale image references only in known text records, preserving the receipt wording.
names = ['AGENTS.md','applications/2026-10-19-java-expanded-opportunities.md','applications/2026-10-19-celonis.md','jobs.html','applications/claims/e27a2fa3d38adcfe1d5bcd6a7fbcaae9227f27d3ef4317d93a1ce554d08a1fe2.json']
for name in names:
    p = root/name
    s = p.read_text(encoding='utf-8')
    s = s.replace('<a href="output/applications/celonis-submitted.png">Receipt</a>', '<a href="applications/2026-10-19-celonis.md">Receipt log</a>')
    s = re.sub(r'(?:Proof |proof )?output/applications/celonis-(?:prepared|submitted|verification)\.png', 'receipt/state verified, screenshot removed', s)
    p.write_text(s, encoding='utf-8')
for p in resolved:
    absolute = p.resolve()
    assert absolute.parent in [(root/'output/applications').resolve(),(root/'tmp/pdfs').resolve()]
    if absolute.exists():
        absolute.unlink()
        print('Removed:', absolute.name)
p = root/'applications/2026-10-19-celonis.md'
s = p.read_text(encoding='utf-8')
s += '\nImage cleanup Oct19: resolved Celonis prepared/submitted/verification screenshots and two PDF page renders removed; final PDF retained. Verified receipt text remains above; official confirmation URL: https://job-boards.greenhouse.io/celonis/jobs/7997059003/confirmation .\n'
p.write_text(s, encoding='utf-8')
print('Kept open Mollie renders mollie-1.png and mollie-2.png; PDFs retained.')
