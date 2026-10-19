from pathlib import Path
from bs4 import BeautifulSoup
r=Path(__file__).resolve().parents[1]
p=r/'jobs.html'
s=p.read_text(encoding='utf-8')
assert len(BeautifulSoup(s,'html.parser').select('article[data-status=Submitted]'))==34
s=s.replace('<strong>34</strong>Applications submitted','<strong>35</strong>Applications submitted').replace('31 / 52 submitted','32 / 52 submitted').replace('2026: 21 remaining','2026: 20 remaining')
card='''<article data-status="Submitted"><span class="badge">Submitted</span><h2>Celonis</h2><h3>(Senior) Backend Software Engineer (Java) - Metadata Platform DB</h3><dl><dt>Location</dt><dd>Munich hybrid; sponsorship required, support unconfirmed.</dd><dt>Next action</dt><dd>Submitted Oct19 after approved emailed verification; confirmation receipt verified. PDF attached, salary Negotiable, two-month notice subject to visa. Work authorization No, sponsorship and relocation Yes. Optional demographics untouched. Do not duplicate.</dd></dl><div class="links"><a href="https://job-boards.greenhouse.io/celonis/jobs/7997059003">Role</a><a href="roles/celonis.html">CV</a><a href="output/applications/celonis-submitted.png">Receipt</a></div></article>'''
s=s.replace('<div class="grid" id="jobs">','<div class="grid" id="jobs">\n    '+card)
assert len(BeautifulSoup(s,'html.parser').select('article[data-status=Submitted]'))==35
p.write_text(s,encoding='utf-8')
for filename,old,new in [
 ('COMPANIES.md','PICKED7997059003; Munich hybrid, visa support/relocation funding unconfirmed. PDF prepared; awaiting recipient-specific data/privacy/truthfulness approval. No data uploaded/submitted','Submitted7997059003 Oct19; confirmation receipt verified after approved emailed verification. Munich hybrid, visa support/relocation funding unconfirmed. PDF attached, salary Negotiable, work right No, sponsorship/relocation Yes; optional demographics untouched'),
 ('home.html','Celonis: PICKED, application prepared.','Celonis: submitted 19 October; receipt verified.')]:
 p=r/filename;s=p.read_text(encoding='utf-8');assert old in s;s=s.replace(old,new);p.write_text(s,encoding='utf-8')
final='Celonis FINAL Oct19: submitted after user-approved Gmail code retrieval and human-verification. Official /7997059003/confirmation says Thank you for applying / Your application has been received. Proof output/applications/celonis-submitted.png. PDF attached, Negotiable salary, two-month notice subject to visa, work authorization No, sponsorship/relocation Yes. Optional demographic questions/consent untouched. Total35,target32/52,20 remaining. Application/Gmail tabs closed; no verification pending. Claim submitted; do not duplicate. No active file owner.'
for filename in ['AGENTS.md','applications/2026-10-19-celonis.md','applications/2026-10-19-java-expanded-opportunities.md']:
 p=r/filename;s=p.read_text(encoding='utf-8');s=s.replace('`nCURRENT','CURRENT');p.write_text(s+'\n\n'+final+'\n',encoding='utf-8')
p=r/'applications/2026-10-19-celonis.md';s=p.read_text(encoding='utf-8');s=s.replace('Status: awaiting recipient-specific disclosure approval. No data entered/uploaded/submitted.','Status: SUBMITTED; official confirmation receipt verified after approved emailed human-verification.');p.write_text(s,encoding='utf-8')
print('Tracker verified:35 submitted; target32/52. Hub, ledger and handoffs synchronized.')
