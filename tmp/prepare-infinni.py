from pathlib import Path
import re
root = Path(__file__).resolve().parents[1]
s = (root/'index.html').read_text(encoding='utf-8')
s = re.sub(r'<title>.*?</title>', '<title>Senior Backend Software Engineer (Java) — CV</title>', s)
s = s.replace('<body class="tight">','<body class="no-photo tight">')
s = s.replace('Senior Java Backend Engineer / Technical Lead</p>', 'Senior Backend Software Engineer (Java)</p>')
s = re.sub(r'<p class="tagline">.*?</p>', '<p class="tagline">Java · Spring Boot · Kafka · AWS · Distributed Systems</p>', s, count=1)
s = s.replace('Senior Java Backend Engineer and Technical Lead with 10+ years designing and scaling high-throughput, distributed backend platforms in Java and Spring Boot.', 'Senior Java Backend Engineer and Technical Lead with 10+ years building scalable Java / Spring Boot services and event-driven platforms across high-scale consumer and SaaS products.')
s = re.sub(r'<p class="relocation">.*?</p>', '<p class="relocation"><b>Relocation:</b> Open to relocation to Tenerife, Spain; employment visa sponsorship required.</p>', s, count=1)
rows = re.findall(r'    <p class="skill-row">.*?</p>', s)
assert len(rows)==7
s = s.replace('\n'.join(rows), '\n'.join(rows[i] for i in [0,1,2,3,5,4,6]))
s = s.replace('Docker, Kubernetes, AWS, Azure, Google Cloud', 'AWS, Docker, Kubernetes, Azure, Google Cloud')
(root/'roles/infinni.html').write_text(s, encoding='utf-8')
r = (root/'tmp/render-celonis.py').read_text(encoding='utf-8').replace('celonis','infinni')
(root/'tmp/render-infinni.py').write_text(r, encoding='utf-8')
