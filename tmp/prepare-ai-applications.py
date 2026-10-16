from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
master = (root / 'index.html').read_text(encoding='utf-8-sig')
roles = {
    'imagineart': ('Senior Backend Engineer',
        'LLM Integrations · Distributed Systems · Kafka · PostgreSQL · Kubernetes · Java',
        'Senior Backend Engineer and Technical Lead building AI-enabled multi-tenant SaaS and distributed platforms with Java and Spring Boot.',
        '<b>Location:</b> Karachi, Pakistan; interested in remote opportunities.',
        'ImagineArt — GenAI platform backend; production AI automation, asynchronous systems and architecture ownership.',
        'AI / GenAI SaaS (Civi Tax LLM+RPA) + distributed systems / Kafka',
        'Pakistan; posting conflicts: Islamabad onsite metadata / fully remote description; confirm'),
    'elevenlabs': ('Full-Stack Engineer (Backend Leaning)',
        'LLM Integrations · Backend APIs · Distributed Systems · Kubernetes · Cloud · Java',
        'Backend-focused engineer and Technical Lead integrating LLMs into production SaaS, with 10+ years designing distributed platforms in Java and Spring Boot.',
        '<b>Remote:</b> Based in Karachi, Pakistan; open to international remote opportunities.',
        'ElevenLabs — AI product platform; production LLM integrations, APIs, cloud delivery and scale.',
        'AI / LLM product engineering (Civi Tax, Sellify AI, HanCraft)',
        'Global remote per description; Pakistan selectable eligibility to confirm; Python expertise gap'),
    'agoda': ('Technical Lead / Full-Stack Engineer',
        'Java · Spring Boot · LLM Integrations · React / Next.js · REST / gRPC · Team Leadership',
        'Technical Lead and backend-focused full-stack engineer with production LLM integrations and 10+ years designing distributed Java and Spring Boot platforms.',
        '<b>Relocation:</b> Based in Karachi, Pakistan; open to Bangkok relocation with employer visa sponsorship and relocation support.',
        'Agoda — Staff Full Stack AI target; Java architecture, AI integrations and technical leadership; Bangkok relocation.',
        'AI product engineering + high-scale consumer (Civi Tax / Sellify AI / STC Bank)',
        'Bangkok hybrid; visa sponsorship and relocation explicitly provided; Staff/full-stack stretch'),
}

for company, (title, tagline, lead, location, desc, domain, geography) in roles.items():
    path = root / 'roles' / f'{company}.html'
    assert not path.exists(), f'Preserve existing version: {path}'
    cv = re.sub(r'<title>.*?</title>', f'<title>{title} — CV</title>', master, count=1)
    cv = cv.replace('<body class="tight">', '<body class="no-photo tight">', 1)
    cv = re.sub(r'(<p class="title">).*?(</p>)', lambda m: m[1]+title+m[2], cv, count=1)
    cv = re.sub(r'(<p class="tagline">).*?(</p>)', lambda m: m[1]+tagline+m[2], cv, count=1)
    cv = re.sub(r'(<p class="relocation">).*?(</p>)', lambda m: m[1]+location+m[2], cv, count=1)
    old_lead = 'Senior Java Backend Engineer and Technical Lead with 10+ years designing and scaling high-throughput, distributed backend platforms in Java and Spring Boot.'
    assert old_lead in cv
    cv = cv.replace(old_lead, lead, 1)
    rows = re.findall(r'^    <p class="skill-row">.*</p>$', cv, flags=re.M)
    order = [4, 0, 1, 3, 2, 6, 5] if company != 'imagineart' else [4, 1, 0, 2, 3, 5, 6]
    assert len(rows) == 7
    cv = cv.replace('\n'.join(rows), '\n'.join(rows[i] for i in order), 1)
    first_list = re.search(r'      <ul class="bullets">\n(.*?)\n      </ul>', cv, flags=re.S)
    bullets = first_list[1].splitlines()
    assert len(bullets) == 4
    new_list = '\n'.join(bullets[i] for i in [3, 1, 2, 0])
    cv = cv[:first_list.start(1)] + new_list + cv[first_list.end(1):]
    old_tech = 'Java 17, Spring Boot 3, Microservices, PostgreSQL, Kubernetes, Azure, Keycloak, GitHub Actions, Python, Gemini AI, UiPath Studio, RPA, Next.js'
    new_tech = 'Gemini AI, Python, UiPath Studio, RPA, Java 17, Spring Boot 3, Microservices, PostgreSQL, Kubernetes, Azure, Keycloak, GitHub Actions, Next.js'
    assert old_tech in cv
    cv = cv.replace(old_tech, new_tech, 1)
    path.write_text(cv, encoding='utf-8', newline='\r\n')

hub_path = root / 'home.html'
hub = hub_path.read_text(encoding='utf-8-sig')
cards = []
for company, data in roles.items():
    title, _, _, _, desc, _, _ = data
    cards.append(f'''    <a class="card" href="roles/{company}.html">
      <span class="role">{title}</span>
      <span class="file">roles/{company}.html</span>
      <span class="desc">{desc}</span>
      <span class="tags"><span class="tag">AI / LLM SaaS</span><span class="tag">Backend · Cloud</span><span class="tag">no-photo tight</span></span>
    </a>''')
anchor = '  <div class="grid" id="roles">'
assert hub.count(anchor) == 1
hub = hub.replace(anchor, anchor+'\n'+'\n'.join(cards), 1)
hub_path.write_text(hub, encoding='utf-8', newline='\r\n')

ledger_path = root / 'COMPANIES.md'
ledger = ledger_path.read_text(encoding='utf-8-sig')
new_rows = []
names = {'imagineart': 'ImagineArt', 'elevenlabs': 'ElevenLabs', 'agoda': 'Agoda'}
for company, data in roles.items():
    title, _, _, _, _, domain, geography = data
    new_rows.append(f'| 2026-10-16 | {names[company]} | {title} | [roles/{company}.html](roles/{company}.html) | {domain} | `no-photo tight` | {geography}; prepared, not submitted |')
assert '\n<!--' in ledger
ledger = ledger.replace('\n<!--', '\n'+'\n'.join(new_rows)+'\n\n<!--', 1)
ledger_path.write_text(ledger, encoding='utf-8', newline='\r\n')
print('Prepared three tailored HTML CVs; registered hub and ledger. No master changes.')
