import json
p=open('fonte/page.html').read();geo=open('fonte/geo.json').read()
open('index.html','w').write(p.replace('/*GEO*/',geo).replace('/*STATE*/','{"soldiers":[]}'))
