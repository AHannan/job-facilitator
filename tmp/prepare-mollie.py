from pathlib import Path
import re
root = Path(__file__).resolve().parents[1]
s = (root/'index.html').read_text(encoding='utf-8')
s = re.sub(r'<title>.*?</title>', '<title>Senior Application Engineer — CV</title>', s)
s = s.replace('<body class="tight">', '<body class="no-photo tight">')
s = s.replace('<p class="title">Senior Java Backend Engineer / Technical Lead</p>', '<p class="title">Senior Application Engineer</p>')
s = re.sub(r'<p class="tagline">.*?</p>', '<p class="tagline">Java · Spring Boot · Distributed Systems · Banking · Technical Leadership</p>', s, count=1)
s = s.replace('Senior Java Backend Engineer and Technical Lead with 10+ years designing and scaling high-throughput, distributed backend platforms in Java and Spring Boot.', 'Senior Java Backend Engineer and Technical Lead with 10+ years designing and scaling distributed Java / Spring Boot platforms, including merchant onboarding, KYC and digital banking services.')
s = re.sub(r'<p class="relocation">.*?</p>', '<p class="relocation"><b>Relocation:</b> Open to relocation to Lisbon, Portugal; employment visa sponsorship required.</p>', s, count=1)
rows = re.findall(r'    <p class="skill-row">.*?</p>', s)
assert len(rows) == 7
s = s.replace('\n'.join(rows), '\n'.join(rows[i] for i in [0,1,2,5,3,4,6]))
(root/'roles/mollie.html').write_text(s, encoding='utf-8')
r = (root/'tmp/render-celonis.py').read_text(encoding='utf-8').replace('celonis','mollie')
(root/'tmp/render-mollie.py').write_text(r, encoding='utf-8')
home = root/'home.html'
h = home.read_text(encoding='utf-8')
marker = '<div class="grid" id="roles">'
assert marker in h and 'roles/mollie.html' not in h
h = h.replace(marker, marker + '''
    <a class="card" href="roles/mollie.html">
      <span class="role">Senior Application Engineer</span>
      <span class="file">roles/mollie.html</span>
      <span class="desc">Mollie, Lisbon — Java banking services, distributed systems and technical leadership; visa sponsorship required.</span>
      <span class="tags"><span class="tag">Java · Banking</span><span class="tag">Mentoring · Scale</span><span class="tag">no-photo tight</span></span>
    </a>''', 1)
home.write_text(h, encoding='utf-8')
ledger = root/'COMPANIES.md'
c = ledger.read_text(encoding='utf-8')
assert '| Mollie |' not in c
c = c.replace('<!--\nRow template', '| 2026-10-19 | Mollie | Senior Application Engineer | [roles/mollie.html](roles/mollie.html) | Banking / Java distributed services and mentoring | `no-photo tight` | Lisbon; visa sponsorship required, support unconfirmed. Application preparing, no data disclosed |\n\n<!--\nRow template', 1)
ledger.write_text(c, encoding='utf-8')
print('Mollie tailored HTML registered; master unchanged')
