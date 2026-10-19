from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
s = (root/'index.html').read_text(encoding='utf-8')
s = re.sub(r'<title>.*?</title>', '<title>Senior Backend Software Engineer (Java) — CV</title>', s)
s = re.sub(r'^<body[^>]*>', '<body class="no-photo tight">', s, count=1, flags=re.M)
s = re.sub(r'(<[^>]+class="title">).*?(</[^>]+>)', r'\g<1>Senior Backend Software Engineer (Java)\2', s, count=1)
s = re.sub(r'(<[^>]+class="tagline">).*?(</[^>]+>)', r'\g<1>Java · PostgreSQL · Kubernetes · Distributed Systems\2', s, count=1)
s = s.replace('Senior Java Backend Engineer and Technical Lead with 10+ years designing and scaling high-throughput, distributed backend platforms in Java and Spring Boot.', 'Senior Java Backend Engineer and Technical Lead with 10+ years building distributed backend platforms, with hands-on PostgreSQL, Kubernetes and Java / Spring Boot experience across regulated and high-scale systems.')
s = re.sub(r'<p class="relocation">.*?</p>', '<p class="relocation"><b>Relocation:</b> Open to hybrid relocation to Munich, Germany; employment visa sponsorship required.</p>', s, count=1)
rows = re.findall(r'    <p class="skill-row">.*?</p>', s)
assert len(rows)==7
ordered = [rows[i] for i in [0,2,3,1,5,4,6]]
s = s.replace('\n'.join(rows), '\n'.join(ordered))
s = s.replace('Kafka, Redis, PostgreSQL, SQL Server, MySQL, Flyway, Liquibase, advanced SQL', 'PostgreSQL, advanced SQL, Flyway, Liquibase, Kafka, Redis, SQL Server, MySQL')
(root/'roles/celonis.html').write_text(s, encoding='utf-8')
r = (root/'tmp/render-wolt.py').read_text(encoding='utf-8').replace('wolt','celonis')
(root/'tmp/render-celonis.py').write_text(r, encoding='utf-8')
print('Tailored HTML and native PDF renderer prepared')
