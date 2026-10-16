from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
master = (root / 'index.html').read_text(encoding='utf-8-sig')
targets = {
 'adyen': ('Adyen', 'Senior Java Software Engineer',
   'Java · PostgreSQL · REST APIs · Distributed Systems · Kafka · Banking',
   'Senior Java Backend Engineer and Technical Lead with 10+ years building distributed platforms, including digital banking and merchant services.',
   'Banking / fintech: STC Bank merchant portal, KYC, REST/gRPC, Kafka, PostgreSQL',
   'Amsterdam office-first; needs visa sponsorship; Greenhouse 7369512 verified live'),
 'picnic': ('Picnic', 'Tech Lead (Java)',
   'Java 17/21 · Spring Boot · Team Leadership · Kafka · PostgreSQL · Kubernetes',
   'Java Technical Lead with 10+ years building distributed backend platforms and leading cross-functional engineering delivery in Java and Spring Boot.',
   'Java backend leadership + high-scale platforms: current 8-member team and STC Bank',
   'Amsterdam office-led; relocation support advertised; JT8TU1ZC verified live'),
 'spilberg': ('Spilberg — Amsterdam client undisclosed', 'Senior Software Engineer (Java)',
   'Java · Spring Boot · Microservices · Docker / Kubernetes · SQL · AI-assisted Development',
   'Senior Java Backend Engineer and Technical Lead with 10+ years delivering distributed Java and Spring Boot platforms in international agile teams.',
   'Java / Spring backend, cloud, containers and AI-assisted development',
   'Amsterdam hybrid 1–2 onsite days; 12-month payroll contract; screenshot advertises sponsorship; exact post/contact pending'),
}
old_lead = 'Senior Java Backend Engineer and Technical Lead with 10+ years designing and scaling high-throughput, distributed backend platforms in Java and Spring Boot.'
for slug, (company,title,tagline,lead,domain,location) in targets.items():
 p=root/'roles'/f'{slug}.html'
 assert not p.exists(), f'Existing version must be reused: {p}'
 s=re.sub(r'<title>.*?</title>',f'<title>{title} — CV</title>',master,count=1)
 s=s.replace('<body class="tight">','<body class="no-photo tight">',1)
 s=re.sub(r'(<p class="title">).*?(</p>)',lambda m:m[1]+title+m[2],s,count=1)
 s=re.sub(r'(<p class="tagline">).*?(</p>)',lambda m:m[1]+tagline+m[2],s,count=1)
 s=re.sub(r'(<p class="relocation">).*?(</p>)',lambda m:m[1]+'<b>Relocation:</b> Based in Karachi, Pakistan; open to Amsterdam relocation with employer visa sponsorship.'+m[2],s,count=1)
 assert old_lead in s
 s=s.replace(old_lead,lead,1)
 rows=re.findall(r'^    <p class="skill-row">.*</p>$',s,re.M)
 assert len(rows)==7
 order=[0,1,2,3,5,4,6] if slug!='picnic' else [0,5,1,2,3,4,6]
 s=s.replace('\n'.join(rows),'\n'.join(rows[i] for i in order),1)
 block=re.search(r'      <ul class="bullets">\n(.*?)\n      </ul>',s,re.S)
 bullets=block[1].splitlines()
 order=[1,0,2,3] if slug!='picnic' else [0,1,2,3]
 s=s[:block.start(1)]+'\n'.join(bullets[i] for i in order)+s[block.end(1):]
 p.write_text(s,encoding='utf-8',newline='\r\n')

p=root/'home.html'
s=p.read_text(encoding='utf-8-sig')
cards=[]
for slug,(company,title,tagline,lead,domain,location) in targets.items():
 cards.append(f'''    <a class="card" href="roles/{slug}.html">
      <span class="role">{title}</span>
      <span class="file">roles/{slug}.html</span>
      <span class="desc">{company} — {domain}; Amsterdam relocation.</span>
      <span class="tags"><span class="tag">Java · Spring</span><span class="tag">Backend</span><span class="tag">no-photo tight</span></span>
    </a>''')
anchor='  <div class="grid" id="roles">'
assert s.count(anchor)==1
s=s.replace(anchor,anchor+'\n'+'\n'.join(cards),1)
p.write_text(s,encoding='utf-8',newline='\r\n')
p=root/'COMPANIES.md'
s=p.read_text(encoding='utf-8-sig')
rows=[]
for slug,(company,title,tagline,lead,domain,location) in targets.items():
 rows.append(f'| 2026-10-16 | {company} | {title} | [roles/{slug}.html](roles/{slug}.html) | {domain} | `no-photo tight` | {location}; prepared, not submitted |')
anchor='\n\n<!--'
assert anchor in s
s=s.replace(anchor,'\n'+'\n'.join(rows)+anchor,1)
p.write_text(s,encoding='utf-8',newline='\r\n')
print('Prepared Adyen, Picnic and screenshot-specific Spilberg Java CVs; hub and ledger registered.')
