from pathlib import Path
import json,html,random,math
J=json.loads(Path(__file__).with_name('PowerBI_Visual_UX_Catalog.json').read_text())
e=lambda t:html.escape(str(t or ''),quote=True)
paths={x['id']:x for x in J['patterns']}
# Only independent schematic miniatures, not derivative screenshots.
def preview(t):
 s=['<svg viewBox="0 0 340 132" width="100%" height="132" aria-label="Schematic chart preview" role="img" xmlns="http://www.w3.org/2000/svg">','<rect width="340" height="132" rx="10" fill="#f6f9fe"/>']
 if t=='ecdf13':
  s.append('<path d="M35 12V112H325" fill="none" stroke="#a4b5c0"/><path d="M35 112H93V92H108V72H122V52H137V32H151V12H325" fill="none" stroke="#176d83" stroke-width="3"/><path d="M35 112H64V82H78V52H93V32H209V22H267V12H325" fill="none" stroke="#b15c35" stroke-width="3" stroke-dasharray="6 3"/><path d="M151 12V112" stroke="#8295a1" stroke-dasharray="3 3"/><text x="151" y="126" text-anchor="middle" font-size="10" fill="#25445a">SLA threshold</text>')
 elif t=='adj11':
  for i in range(8):
   for j in range(8):
    fill='#137c80' if (i,j) in [(0,2),(1,2),(2,3),(3,4),(3,5),(4,5),(4,6),(5,7),(6,7)] else '#f0c575' if i==7 and j!=7 else '#c6d1d9' if i==j else '#e8eef2'
    s.append(f'<rect x="{111+j*14}" y="{7+i*14}" width="13" height="13" fill="{fill}"/>')
  s.append('<text x="104" y="16" text-anchor="end" font-size="10" fill="#25445a">Upstream</text><text x="235" y="16" font-size="10" fill="#25445a">Direct edges</text>')
 elif t=='status09':
  for col,label in enumerate(['Ingest','Transform','Model','Release']):
   x=7+col*83;s.append(f'<rect x="{x}" y="10" width="78" height="112" rx="5" fill="#e5edf1"/><text x="{x+39}" y="25" text-anchor="middle" font-size="10" fill="#25445a">{label}</text>')
   for j in range(3):
    color='#147c79' if col*3+j in [0,1,2,3,4,6,7,9] else '#b95332' if col*3+j in [5,8] else '#8798a4';y=33+j*28;s.append(f'<rect x="{x+9}" y="{y}" width="60" height="21" rx="4" fill="{color}"/><text x="{x+39}" y="{y+14}" text-anchor="middle" font-size="10" fill="white">{col*3+j+1}</text>')
 elif t=='cycle06':
  for m in range(6):
   x=13+m*54;y=72-((m*11)%35)
   s.append(f'<path d="M{x} {y}h45" stroke="#a1744a" stroke-dasharray="3 2"/><path d="M{x+3} {y+12}l12 -8 12 5 12 -18" fill="none" stroke="#176d83" stroke-width="2"/><text x="{x+22}" y="113" text-anchor="middle" font-size="10" fill="#53697b">{["Jan","Feb","Mar","Apr","May","Jun"][m]}</text>')
 elif t=='lipstick06':
  for i,(a,b) in enumerate([(160,190),(218,180),(108,150),(180,180)]):
   y=12+i*29;s.append(f'<rect x="65" y="{y}" width="{b}" height="19" fill="#bdcbd3"/><rect x="65" y="{y+5}" width="{a}" height="9" fill="#176d83"/><text x="8" y="{y+14}" font-size="10" fill="#53697b">Team {i+1}</text><text x="330" y="{y+14}" text-anchor="end" font-size="10" fill="#53697b">{a-b:+}</text>')
 elif t=='layerdensity04':
  import math
  for i in range(17):
   for j in range(10):
    a=math.exp(-((i-5)**2/10+(j-6)**2/5))+.5*math.exp(-((i-12)**2/7+(j-3)**2/4));b=math.exp(-((i-12)**2/6+(j-3)**2/4))
    s.append(f'<rect x="{30+i*17}" y="{10+j*10}" width="17" height="10" fill="#64748b" opacity="{min(.9,a):.3f}"/><rect x="{30+i*17}" y="{10+j*10}" width="17" height="10" fill="#c85e24" opacity="{min(.9,b):.3f}"/>')
  s.append('<text x="30" y="124" font-size="10" fill="#53697b">Gray: all runs · Orange: failure shape</text>')
 elif t=='metric':
  for x,y,w,label,fill in [(127,7,86,'Total AR','#123b6b'),(13,59,90,'0–60 days','#1d7c95'),(124,59,92,'61–120','#1d7c95'),(237,59,90,'120+','#b55c45'),(236,102,40,'Payer A','#64748b'),(287,102,40,'Payer B','#64748b')]:
   s.append(f'<rect x="{x}" y="{y}" width="{w}" height="27" rx="5" fill="{fill}"/><text x="{x+w/2}" y="{y+17}" text-anchor="middle" fill="white" font-size="10">{label}</text>')
  s+=['<path d="M170 34v15H58v10M170 49v10M170 49h112v10M282 86v7h-27v9M282 93h25v9" stroke="#92abc1" stroke-width="2" fill="none"/>']
 elif t=='spc':
  s+=['<path d="M22 100H322M22 14V100" stroke="#ced8e7"/><path d="M22 35H322M22 61H322M22 86H322" stroke="#96aab8" stroke-dasharray="5 5"/>']
  vals=[62,57,66,60,71,64,53,59,57,39,32,36,42,38,30,25,29,22,17,21]
  coords=' '.join(f'{24+i*15},{v}' for i,v in enumerate(vals))
  s.append(f'<polyline fill="none" stroke="#1f7299" stroke-width="2.5" points="{coords}"/>')
  s+=['<circle cx="294" cy="17" r="5" fill="#c9514f"/><text x="235" y="15" fill="#b4433c" font-size="10">Signal</text>']
 elif t=='funnel':
  s+=['<path d="M25 112H324M25 9V112" stroke="#ced8e7"/><path d="M30 16Q90 51 320 58M30 105Q90 73 320 64" fill="none" stroke="#d18e46" stroke-width="2" stroke-dasharray="5 3"/><path d="M30 61H319" stroke="#a5b6cb" stroke-dasharray="4 3"/>']
  for x,y in [(39,33),(55,88),(72,57),(90,71),(104,45),(137,66),(160,56),(177,71),(220,61),(244,57),(285,64),(309,58)]:
   s.append(f'<circle cx="{x}" cy="{y}" r="4" fill="{"#c4544f" if y<47 or y>82 else "#27759b"}"/>')
 elif t=='loess':
  s+=['<path d="M24 12V111H326" stroke="#cbd5e1"/>']
  vals=[88,64,97,67,91,73,84,78,81,70,69,53,62,42,67,39,40,22,34,25,18]
  for i,v in enumerate(vals):s.append(f'<circle cx="{25+i*14}" cy="{v}" r="3.2" fill="#9fb2c8"/>')
  s.append('<path d="M25 83C80 84 100 77 143 71S235 49 305 27" fill="none" stroke="#e08e45" stroke-width="4"/>')
 elif t=='annotations':
  s+=['<path d="M22 110H320M22 14V110" stroke="#cbd5e1"/><path d="M24 94L52 85L79 89L106 64L134 77L162 55L189 61L215 43L245 53L275 30L315 28" fill="none" stroke="#20748c" stroke-width="2.8"/>','<path d="M106 12V108M245 12V108" stroke="#bb7651" stroke-dasharray="4 4"/>','<rect x="66" y="12" width="80" height="17" rx="5" fill="#fbe4d9"/><text x="106" y="23" fill="#8e4a2a" text-anchor="middle" font-size="10">Rule change</text>','<rect x="205" y="12" width="81" height="17" rx="5" fill="#fbe4d9"/><text x="245" y="23" fill="#8e4a2a" text-anchor="middle" font-size="10">Deploy</text>']
 elif t=='gradient':
  for i,c in enumerate(['#b5dbf7','#96c6e4','#78b0ce','#5194b0','#2c778f']):
   s.append(f'<path d="M30 {108-i*15} C90 {94-i*8} 140 {100-i*9} 200 {68-i*8}S290 {59-i*8} 320 {48-i*8}L320 112L30 112Z" fill="{c}" opacity="0.68"/>')
  s.append('<path d="M22 10V112H322" stroke="#cbd5e1" fill="none"/>')
 elif t=='euler':
  s+=['<circle cx="120" cy="67" r="57" fill="#66abc5" fill-opacity=".6" stroke="#2780aa" stroke-width="2"/>','<circle cx="195" cy="67" r="57" fill="#dfa36a" fill-opacity=".5" stroke="#b36d34" stroke-width="2"/>','<circle cx="161" cy="78" r="27" fill="#557b9d" fill-opacity=".46" stroke="#254f73" stroke-width="2"/>','<text x="105" y="60" fill="#16324a" font-size="13" text-anchor="middle">Edit A</text>','<text x="208" y="60" fill="#734019" font-size="13" text-anchor="middle">Edit B</text>','<text x="160" y="82" fill="white" font-size="11" text-anchor="middle">Both</text>']
 elif t=='barcode':
  for row in range(3):
   y=29+row*38;s.append(f'<text x="19" y="{y+5}" font-size="11" fill="#537084">P{row+1}</text>')
   for i in range(29):
    x=57+(i*12+(i*13*row)%13 + int(4*math.sin(i+row)))
    if x>325:continue
    s.append(f'<path d="M{x} {y-10}v19" stroke="{["#377e99","#ce8a4d","#52779a"][row]}" stroke-width="{(i%4==0)+1}" opacity=".83"/>')
 elif t=='finance':
  lbls=['Charges','Adj.','Net','Cash']
  for i,lbl in enumerate(lbls):
   y=10+i*30;s.append(f'<rect x="15" y="{y}" width="307" height="26" rx="4" fill="{"#ebf0f5" if i%2==0 else "#f8fafb"}"/>')
   s.append(f'<text x="24" y="{y+17}" font-size="11" fill="#3e5162">{lbl}</text>')
   s.append(f'<text x="157" y="{y+17}" font-size="11" fill="#253749">${[20.0,3.2,16.8,13.1][i]:.1f}M</text>')
   s.append(f'<rect x="214" y="{y+8}" width="{(i+2)*20}" height="7" rx="2" fill="{["#3987a0","#d0904b","#3987a0","#6ca99a"][i]}"/>')
 elif t=='dualheat':
  import itertools
  for row in range(4):
   s.append(f'<text x="7" y="{27+row*26}" font-size="9" fill="#46647a">P{row+1}</text>')
   for col in range(6):
    v=(row*2+col*3)%13;c='#bedbdd' if v<5 else '#ffc978' if v<10 else '#d97765'
    x=42+col*46;y=9+row*26
    s.append(f'<rect x="{x}" y="{y}" width="41" height="22" rx="3" fill="{c}"/><text x="{x+20}" y="{y+15}" font-size="9" fill="#26374a" text-anchor="middle">{92+row*24+col*5}</text>')
 elif t=='cohort':
  for row in range(5):
   s.append(f'<text x="7" y="{24+row*22}" font-size="9" fill="#46647a">M{row+1}</text>')
   for col in range(6-row):
    v=.13+col*.11+row*.008;c=['#eaf2fd','#ccdfec','#a1c2d6','#689fbc','#377d9f','#215371'][min(5,col)]
    s.append(f'<rect x="{40+col*48}" y="{8+row*22}" width="44" height="18" rx="3" fill="{c}"/><text x="{62+col*48}" y="{21+row*22}" font-size="9" text-anchor="middle" fill="{ "white" if col>=4 else "#24384f"}">{v*100:.0f}%</text>')
 elif t=='horizon':
  for row in range(4):
   y=19+row*29
   s.append(f'<text x="5" y="{y+4}" font-size="10" fill="#537084">P{row+1}</text><line x1="37" y1="{y}" x2="329" y2="{y}" stroke="#acc1d0"/>')
   pp=' '.join(f'{39+i*15},{y- (8+6*math.sin(i*.7+row)+5*math.cos(i*.37+row*.3)):.1f}' for i in range(20))
   s.append(f'<polyline points="{pp}" fill="none" stroke="{["#4788ae","#db8a65","#3f8897","#9a84ae"][row]}" stroke-width="2.8"/>')
 elif t=='ridges':
  for row in range(4):
   y=110-row*28;c=['#6d95a9','#9a82bc','#dd9a70','#70a899'][row]
   coords=[(42+i*5,y-23*math.exp(-((i-(26+row*3))/12)**2)-8*math.exp(-((i-12)/4)**2)) for i in range(56)]
   path='M'+f'{coords[0][0]},{y} '+' L'.join(f'{x:.0f},{v:.1f}' for x,v in coords)+' L317,'+str(y)+' Z'
   s.append(f'<path d="{path}" fill="{c}" fill-opacity=".52" stroke="{c}" stroke-width="1.5"/><text x="4" y="{y-3}" font-size="9" fill="#3e5968">P{row+1}</text>')
 elif t=='bullet':
  for i,(name,bar,tar) in enumerate([('NCR',.92,.96),('Denial',.08,.05),('AR days',.69,.5),('Lag',.44,.5)]):
   y=13+i*29;s.append(f'<text x="8" y="{y+14}" font-size="10" fill="#41566a">{name}</text>')
   s.append(f'<rect x="85" y="{y+5}" width="235" height="15" rx="2" fill="#dfe8f0"/><rect x="85" y="{y+5}" width="{int(235*bar)}" height="15" rx="2" fill="{ "#a97849" if i==1 else "#327f9f"}"/><path d="M{85+235*tar:.0f} {y+1}v23" stroke="#263b53" stroke-width="3"/>')
 elif t=='scatter_icons':
  s.append('<path d="M38 14V115H322" stroke="#a1b7ca" stroke-width="2" fill="none"/>')
  for i,(x,y) in enumerate([(62,91),(96,42),(124,77),(151,28),(181,85),(211,61),(257,27),(297,52)]):
   c=['#2c819b','#ce825d','#5d8b78','#9382a8'][i%4]
   s.append(f'<circle cx="{x}" cy="{y}" r="10" fill="{c}"/><text x="{x}" y="{y+3.5}" font-size="9" text-anchor="middle" fill="white">{chr(65+i)}</text>')
 elif t=='waterfall2':
  cols=[(23,29,77,'#377f9c'),(85,65,41,'#c78260'),(146,52,54,'#c78260'),(206,52,44,'#63a48d'),(269,44,62,'#377f9c')]
  labels=['Open','Pay','Adj','New','Close']
  for (x,y,h,c),lab in zip(cols,labels):
   s.append(f'<rect x="{x}" y="{y}" width="36" height="{h}" fill="{c}" rx="2"/><text x="{x+18}" y="{min(124,y+h+13)}" text-anchor="middle" font-size="9" fill="#4d657b">{lab}</text>')
  s.append('<path d="M59 65h26M121 106h25M182 106h24M242 96h27" stroke="#a4b7c7" stroke-dasharray="4 2" stroke-width="1.5"/>')
 elif t=='fp':
  s.append('<rect x="7" y="8" width="65" height="116" rx="5" fill="#233f5d"/>')
  for i in range(5):s.append(f'<rect x="16" y="{20+i*18}" width="45" height="5" rx="2" fill="{ "#aed6e7" if i==1 else "#55738a"}"/>')
  s.append('<rect x="82" y="8" width="251" height="32" rx="5" fill="#dbeefa"/><text x="96" y="28" font-size="11" fill="#25475d">3 exceptions require review</text>')
  for i in range(3):
   x=83+i*85;s.append(f'<rect x="{x}" y="49" width="78" height="31" rx="3" fill="{["#e5f1f6","#f8e8d9","#e5f1f6"][i]}"/>')
  s.append('<rect x="82" y="90" width="251" height="34" rx="4" fill="#edf1f6"/><path d="M95 115L130 100L162 109L205 98L235 105L285 96L321 100" fill="none" stroke="#347d98" stroke-width="2"/>')
 elif t=='radar':
  import math as _m
  cx,cy=170,68
  for radius in (17,37,56):
   pts=' '.join(f'{cx+radius*_m.sin(i*_m.pi/3):.0f},{cy-radius*_m.cos(i*_m.pi/3):.0f}' for i in range(6))
   s.append(f'<polygon points="{pts}" fill="none" stroke="#b8cbda"/>')
  pts=' '.join(f'{cx+r*_m.sin(i*_m.pi/3):.0f},{cy-r*_m.cos(i*_m.pi/3):.0f}' for i,r in enumerate([42,29,49,36,19,45]))
  s.append(f'<polygon points="{pts}" fill="#5898b3" fill-opacity=".36" stroke="#286f95" stroke-width="2"/>')
  for i in range(6):s.append(f'<path d="M{cx},{cy}L{cx+56*_m.sin(i*_m.pi/3):.0f},{cy-56*_m.cos(i*_m.pi/3):.0f}" stroke="#d6e2ed"/>')
 elif t=='peer':
  for i,v in enumerate([5.2,3.7,2.4,0,-.7,-1.6,-2.5]):
   y=13+i*17;z=181+v*22
   s.append(f'<text x="2" y="{y+10}" font-size="9" fill="#52667b">P{i+1}</text>')
   s.append(f'<rect x="{min(181,z):.1f}" y="{y}" width="{abs(z-181):.1f}" height="11" fill="{ "#bd6558" if v>=0 else "#408787"}" rx="2"/>')
   s.append(f'<text x="{z+(5 if v>=0 else -5):.1f}" y="{y+9}" font-size="9" fill="#273f53" text-anchor="{ "start" if v>=0 else "end"}">{v:+.1f}pp</text>')
  s.append('<path d="M181 8v120" stroke="#627e97" stroke-dasharray="3 3"/>')
 elif t=='matrix':
  for i,(lab,val,fill) in enumerate([('All payers',.64,'#285979'),('↳ Payer A',.55,'#62b4a0'),('↳ Payer B',.81,'#c47a61'),('↳ Payer C',.38,'#62b4a0')]):
   y=9+i*29;s.append(f'<rect x="7" y="{y}" width="325" height="25" rx="4" fill="{ "#e5eff8" if i==0 else "#f5f8fc"}"/><text x="14" y="{y+16}" font-size="10" fill="#314b5f">{lab}</text><rect x="190" y="{y+9}" width="{114*val:.0f}" height="9" rx="3" fill="{fill}"/><text x="317" y="{y+17}" text-anchor="end" font-size="9" fill="#354a5c">{100*val:.0f}%</text>')
 elif t=='decisiontable':
  for i,(name,age,value) in enumerate([('Payer A',39,9),('Payer B',26,5),('Payer C',13,3),('Payer D',7,1)]):
   y=9+i*29;c='#c96858' if age>30 else '#d9a65b' if age>20 else '#67a9a0'
   s.append(f'<rect x="7" y="{y}" width="325" height="25" rx="4" fill="#f2f6fa"/><text x="14" y="{y+17}" font-size="10" fill="#28445b">{name}</text><rect x="108" y="{y+5}" width="55" height="15" rx="7" fill="{c}"/><text x="136" y="{y+16}" text-anchor="middle" font-size="9" fill="white">{age} days</text><rect x="181" y="{y+9}" width="{value*10}" height="6" rx="3" fill="#5686a5"/>')
 elif t=='htmltiles':
  for i,(nm,risk) in enumerate([('Payer A','Review'),('Payer B','Stable'),('Payer C','Review')]):
   x=7+i*110;c='#b95e50' if risk=='Review' else '#468c83'
   s.append(f'<rect x="{x}" y="19" width="103" height="93" rx="9" fill="#fff" stroke="#c3d8e4"/><rect x="{x+8}" y="30" width="8" height="45" rx="4" fill="{c}"/><text x="{x+23}" y="43" font-size="11" fill="#2c465b">{nm}</text><text x="{x+23}" y="63" font-size="15" font-weight="bold" fill="#23485f">{9+i*3}.2%</text><text x="{x+23}" y="90" font-size="9" fill="{c}">{risk}</text>')
 elif t=='fieldparam':
  s.append('<rect x="12" y="9" width="316" height="26" rx="6" fill="#e5eff8"/><text x="25" y="26" font-size="10" fill="#284f67">Metric: Denial rate ▾</text><text x="184" y="26" font-size="10" fill="#284f67">Group: Payer ▾</text>')
  for i,v in enumerate([.7,.9,.37,.6,.48]):
   y=45+i*17;s.append(f'<text x="12" y="{y+10}" font-size="9" fill="#536d80">P{i+1}</text><rect x="42" y="{y}" width="{v*250:.0f}" height="10" rx="2" fill="#4787a6"/>')
 elif t=='scatter':
  s.append('<path d="M37 11V117H330" fill="none" stroke="#9bb7c9"/><path d="M47 103L307 34" stroke="#d8a26c" stroke-dasharray="5 4" stroke-width="2"/>')
  for i,(x,y) in enumerate([(58,98),(101,75),(115,86),(148,53),(182,70),(207,44),(251,55),(298,22)]):
   s.append(f'<circle cx="{x}" cy="{y}" r="{4+i//3}" fill="{ "#c76c61" if i in (2,6) else "#3d88a1"}" opacity=".82"/><text x="{x+8}" y="{y-6}" fill="#3f5e73" font-size="8">{chr(65+i)}</text>')
 elif t=='responsive':
  s.append('<rect x="7" y="7" width="244" height="118" rx="6" fill="#f5f9fc" stroke="#cedee9"/><rect x="259" y="7" width="74" height="118" rx="6" fill="#f5f9fc" stroke="#cedee9"/>')
  for i,v in enumerate([.9,.63,.44,.29]):
   y=20+i*27;s.append(f'<rect x="17" y="{y}" width="{v*180:.0f}" height="13" rx="3" fill="#4b90af"/><text x="17" y="{y+22}" font-size="8" fill="#526b80">Payer {chr(65+i)}</text><rect x="266" y="{y}" width="{v*55:.0f}" height="13" rx="2" fill="#4b90af"/>')
 elif t=='peapod':
  for i,vals in enumerate([[.19,.4,.62,.86],[.11,.17,.65,.7],[.4,.51,.61,.81],[.22,.56,.73,.95]]):
   y=20+i*30;low=53+min(vals)*240;high=53+max(vals)*240
   s.append(f'<text x="8" y="{y+4}" font-size="10" fill="#506b7f">P{i+1}</text><path d="M{low:.1f} {y}H{high:.1f}" stroke="#b1c8d8" stroke-width="5" stroke-linecap="round"/>')
   for j,v in enumerate(vals):s.append(f'<circle cx="{53+v*240:.1f}" cy="{y}" r="5" fill="{["#1e7898","#d6a16e","#8d76a4","#58a88d"][j]}"/>')
 elif t=='stemleaf':
  s.append('<rect x="159" y="6" width="40" height="119" rx="4" fill="#e4eef7"/>')
  for i in range(5):
   y=23+i*22;s.append(f'<text x="178" y="{y}" text-anchor="middle" font-size="10" fill="#224963">{i+1}</text>')
   for j in range(6-i):s.append(f'<circle cx="{149-j*19}" cy="{y-4}" r="5" fill="#79a5c0"/>')
   for j in range(i+2):s.append(f'<circle cx="{209+j*19}" cy="{y-4}" r="5" fill="#e0ad86"/>')
 elif t=='satellite':
  for i,v in enumerate([130,236,87]):
   cx=65+i*112;cy=66
   for rad in [18,28,39]:s.append(f'<circle cx="{cx}" cy="{cy}" r="{rad}" fill="none" stroke="#d6e1ed"/>')
   radius=18 if v<100 else 28 if v<200 else 39
   s.append(f'<path d="M{cx} {cy-radius} A{radius} {radius} 0 1 1 {cx-1} {cy-radius}" fill="none" stroke="{["#df9852","#4d96b1","#b7728b"][i]}" stroke-width="6"/>')
   s.append(f'<text x="{cx}" y="{cy+58}" font-size="11" font-weight="bold" text-anchor="middle" fill="#36566d">{v}%</text>')
 elif t=='stripe':
  import math as _m
  for k in range(56):
   v=6+3.5*_m.sin(k*.24)+2*_m.sin(k*.87)
   c='#277c70' if v<=5 else '#d8a04d' if v<=10 else '#bb514c'
   s.append(f'<rect x="{10+5.7*k:.1f}" y="17" width="5.6" height="91" fill="{c}"/>')
  s.append('<text x="12" y="122" fill="#5a6e7e" font-size="9">Jul</text><text x="151" y="122" fill="#5a6e7e" font-size="9">Aug</text><text x="284" y="122" fill="#5a6e7e" font-size="9">Sep</text>')
 elif t=='forecast':
  s.append('<path d="M28 13V115H324" stroke="#afc0d2" stroke-width="1.2" fill="none"/>')
  paths=[('M30 92L77 77L125 74L173 57L221 52L269 35L319 31','#afc1cf','4 4',1.4),('M30 92L77 81L125 70L173 72L221 51L269 48L319 41','#a7c1b1','4 4',1.4),('M30 92L77 85L125 85L173 60L221 63L269 38L319 47','#b994c3','4 4',1.4),('M30 92L77 79L125 77L173 61L221 57L269 40L319 34','#0c77aa','',3.2),('M30 95L77 88L125 71L173 77L221 62','#cc8655','',2.6)]
  for line,color,dash,width in paths:s.append(f'<path d="{line}" stroke="{color}" stroke-width="{width}" stroke-dasharray="{dash}" fill="none"/>')
  s.append('<path d="M221 62V57" stroke="#e07b56" stroke-width="3.5"/><text x="230" y="74" fill="#af6747" font-size="9">+5</text><text x="223" y="120" fill="#526b7c" font-size="9">Actual through Aug</text>')
 elif t=='selector':
  data=[('NCR','97.4%','#328a7a'),('Denials','8.6%','#d4a15a'),('AR days','36.4','#d4a15a'),('Payment lag','29.2','#328a7a')]
  for i,(nm,value,c) in enumerate(data):
   x=7+i*83
   s.append(f'<rect x="{x}" y="18" width="78" height="90" rx="8" fill="#fff" stroke="{c if i==1 else "#c4d5e1"}" stroke-width="{2.6 if i==1 else 1}"/>')
   s.append(f'<text x="{x+39}" y="40" text-anchor="middle" font-size="9" fill="#486375">{nm}</text><text x="{x+39}" y="68" text-anchor="middle" font-size="18" font-weight="bold" fill="#1f4054">{value}</text>')
   s.append(f'<rect x="{x+7}" y="93" width="64" height="5" rx="2" fill="{c}"/>')
  s.append('<text x="12" y="122" fill="#627889" font-size="9">Select a metric to update all comparisons →</text>')
 elif t=='mapicons':
  s.append('<path d="M20 19L61 13L113 31L159 20L204 41L276 28L318 64L278 104L204 95L151 111L84 95L36 108Z" fill="#e2ecf2" stroke="#becedb" stroke-width="2"/>')
  for i,(x,y,size) in enumerate([(77,48,10),(126,70,9),(194,48,14),(258,73,16),(222,86,8)]):
   color=['#3b8a85','#cc8055','#4c779d','#ca6154','#60a694'][i]
   s.append(f'<g transform="translate({x} {y}) rotate({30+i*45})"><path d="M0 {-size}L{size*.65:.1f} {size*.7:.1f}L0 {size*.25:.1f}L{-size*.65:.1f} {size*.7:.1f}Z" fill="{color}" stroke="#fff" stroke-width="1.4"/></g>')
  s.append('<text x="13" y="124" fill="#627889" font-size="9">Magnitude → marker size; true direction → rotation; severity → color</text>')
 elif t=='infooverlay':
  s.append('<rect x="8" y="10" width="324" height="111" rx="8" fill="#ebf1f6"/><rect x="22" y="24" width="296" height="8" rx="3" fill="#c2d4e3"/>')
  for x in [24,126,227]:s.append(f'<rect x="{x}" y="47" width="88" height="59" rx="5" fill="#b9d8e7"/>')
  s+=['<rect x="42" y="11" width="250" height="105" rx="8" fill="#173a55" fill-opacity=".86"/>','<rect x="60" y="24" width="214" height="80" rx="7" fill="#ffffff"/>','<text x="76" y="43" font-size="12" font-weight="bold" fill="#204157">What does denial rate mean?</text>','<text x="76" y="59" font-size="10" fill="#39536a">Denied claims ÷ submitted claims</text>','<text x="76" y="75" font-size="10" fill="#39536a">Green ≤ 5%   •   Red &gt; 10%</text>','<rect x="230" y="83" width="34" height="13" rx="6" fill="#287c9a"/>','<text x="247" y="93" font-size="8" text-anchor="middle" fill="#fff">Close</text>']
 elif t=='milestone':
  for j,name in enumerate(['Semantic','Pipelines','UX library']):
   y=22+j*42;s.append(f'<text x="8" y="{y+4}" font-size="10" fill="#476277">{name}</text><path d="M91 {y}H320" stroke="#93aabb" stroke-width="3"/>')
   for k,x in enumerate([120+8*j,193+4*j,281-3*j]):
    c=['#448BA9','#d49a5f','#2b937d'][k];s.append(f'<circle cx="{x}" cy="{y}" r="7" fill="{c}" stroke="white" stroke-width="2"/>')
  s.append('<text x="96" y="126" font-size="9" fill="#657f90">Nov</text><text x="198" y="126" font-size="9" fill="#657f90">Dec</text><text x="285" y="126" font-size="9" fill="#657f90">Jan</text>')
 elif t=='focusrank':
  import math as _m
  s.append('<path d="M20 10V110H323" stroke="#b6c8d6" fill="none"/>')
  for j in range(7):
   pts=' '.join(f'{38+i*44},{33+12*j+12*_m.sin(i*.73+j):.1f}' for i in range(7))
   s.append(f'<polyline points="{pts}" fill="none" stroke="#c4cfd9" stroke-width="2"/>')
  s.append('<polyline points="38,69 82,55 126,66 170,44 214,51 258,34 302,24" stroke="#267d99" stroke-width="4" fill="none"/>')
  s.append('<rect x="242" y="9" width="82" height="20" rx="5" fill="#e2f3f6"/><text x="283" y="22" font-size="9" text-anchor="middle" fill="#24647d">Payer focus</text>')
 elif t=='thermometer':
  s.append('<rect x="118" y="10" width="55" height="91" rx="27" fill="#dbe5ed"/>')
  s.append('<rect x="129" y="22" width="33" height="81" rx="16" fill="#f5f8fa" stroke="#7394ab"/>')
  s.append('<rect x="132" y="40" width="27" height="61" rx="13" fill="#3d95b1"/><circle cx="145" cy="98" r="23" fill="#3d95b1" stroke="white" stroke-width="4"/>')
  s.append('<text x="204" y="50" fill="#1b526f" font-size="22" font-weight="bold">73%</text><text x="205" y="68" fill="#61788a" font-size="11">73 of 100</text><text x="205" y="88" fill="#61788a" font-size="10">Target progress</text>')
 elif t=='coverageslicer':
  vals=[('Payer A','96.1%',.96,'#287d71'),('Payer B','78.3%',.78,'#bb6454'),('Payer C','88.6%',.88,'#bf954f'),('Payer D','93.1%',.93,'#287d71')]
  for i,(payer,pct,v,c) in enumerate(vals):
   x=10+(i%2)*164;y=8+(i//2)*62
   s.append(f'<rect x="{x}" y="{y}" width="156" height="54" rx="7" fill="#ffffff" stroke="{c}" stroke-width="1.8"/>')
   s.append(f'<text x="{x+10}" y="{y+15}" font-size="9" fill="#61798a">{payer}</text><text x="{x+10}" y="{y+34}" font-size="17" fill="#23435b" font-weight="bold">{pct}</text>')
   s.append(f'<rect x="{x+90}" y="{y+32}" width="54" height="6" rx="3" fill="#dbe5ec"/><rect x="{x+90}" y="{y+32}" width="{54*v:.1f}" height="6" rx="3" fill="{c}"/>')
 elif t=='nativebox':
  s.append('<path d="M30 10V118H331" stroke="#a6bdce" fill="none"/>')
  for i,(low,q1,med,q3,hi) in enumerate([(90,71,60,46,20),(99,80,68,51,31),(111,91,67,49,18),(92,83,70,63,48),(100,77,55,37,15)]):
   x=61+i*58
   s.append(f'<line x1="{x}" x2="{x}" y1="{hi}" y2="{low}" stroke="#678296" stroke-width="2"/>')
   s.append(f'<line x1="{x-11}" x2="{x+11}" y1="{hi}" y2="{hi}" stroke="#678296" stroke-width="2"/><line x1="{x-11}" x2="{x+11}" y1="{low}" y2="{low}" stroke="#678296" stroke-width="2"/>')
   s.append(f'<rect x="{x-13}" y="{q3}" width="26" height="{q1-q3}" rx="2" fill="#84b5bf" stroke="#3f7c96" stroke-width="2"/><line x1="{x-13}" y1="{med}" x2="{x+13}" y2="{med}" stroke="#163f58" stroke-width="2.4"/>')
   s.append(f'<text x="{x}" y="129" font-size="9" text-anchor="middle" fill="#506b80">P{i+1}</text>')
 elif t=='radial':
  import math as _m
  cx,cy=169,67
  for yi in range(5):
   inner=18+yi*11;outer=inner+10
   for m in range(12):
    start=(-_m.pi/2)+m*_m.pi/6+0.015;end=(-_m.pi/2)+(m+1)*_m.pi/6-0.015
    r=18+4*_m.sin(m*.6+yi*.9);c='#bc6957' if r>20 else '#d8ae5b' if r>17 else '#4e9686'
    def pt(R,A):return (cx+R*_m.cos(A),cy+R*_m.sin(A))
    x1,y1=pt(inner,start);x2,y2=pt(outer,start);x3,y3=pt(outer,end);x4,y4=pt(inner,end)
    s.append(f'<path d="M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f} A{outer} {outer} 0 0 1 {x3:.1f} {y3:.1f} L{x4:.1f} {y4:.1f} A{inner} {inner} 0 0 0 {x1:.1f} {y1:.1f} Z" fill="{c}"/>')
  s.append('<text x="169" y="70" font-size="12" text-anchor="middle" fill="#284e67" font-weight="bold">2022–26</text><text x="240" y="18" font-size="11" fill="#526c80">Jan</text><text x="281" y="74" font-size="11" fill="#526c80">Apr</text><text x="240" y="123" font-size="11" fill="#526c80">Jul</text>')
 elif t=='nativegantt':
  s.append('<rect x="4" y="8" width="76" height="111" rx="4" fill="#e9f0f5"/>')
  for i,(label,x,w,done) in enumerate([('Ingest',94,99,.8),('Model',145,92,.36),('QA',204,83,.12),('UAT',260,54,0)]):
   y=18+i*25;c=['#2d83a1','#417d9a','#53a38f','#bf8a63'][i]
   s.append(f'<text x="10" y="{y+8}" font-size="10" fill="#466279">{label}</text><rect x="{x}" y="{y}" width="{w}" height="15" rx="3" fill="{c}" opacity=".34"/><rect x="{x}" y="{y}" width="{max(w*done,1):.1f}" height="15" rx="3" fill="{c}"/>')
  s.append('<path d="M203 4v112" stroke="#c87655" stroke-width="1.5" stroke-dasharray="3 3"/><path d="M319 99l6 6 -6 6 -6 -6z" fill="#805f9d"/>')
  s.append('<text x="87" y="129" fill="#5b7086" font-size="9">Nov</text><text x="198" y="129" fill="#5b7086" font-size="9">Dec</text><text x="300" y="129" fill="#5b7086" font-size="9">Jan</text>')
 elif t=='skyline':
  stacks=[[0,1,2,2],[0,1,1,2,3,3],[0,1,2,3,3],[0,1,1,2,2,3],[0,1,1,2,3,3]]
  colors=['#3b8cb0','#648ab3','#59a58f','#bd9165']
  for wi,col in enumerate(stacks):
   x=16+wi*64
   for k,cat in enumerate(col):
    y=111-(k+1)*18
    s.append(f'<rect x="{x}" y="{y}" width="57" height="17" rx="1" fill="{colors[cat]}" opacity="{.45 if wi==0 else .91}" stroke="white" stroke-width=".6"/><text x="{x+28}" y="{y+12}" fill="white" font-size="8" text-anchor="middle">T{wi+1}-{k+1}</text>')
   s.append(f'<text x="{x+28}" y="125" fill="#506b80" font-size="9" text-anchor="middle">W{wi+1}</text>')
 elif t=='mekko':
  widths=[68,111,51,77];x=8
  mixes=[[.45,.35,.2],[.2,.45,.35],[.5,.2,.3],[.35,.2,.45]]
  cc=['#3c88a8','#67aa9a','#d3a177']
  for wi,(w,ms) in enumerate(zip(widths,mixes)):
   y=112
   for ci,v in enumerate(ms):
    h=v*96;y-=h
    s.append(f'<rect x="{x}" y="{y:.1f}" width="{w-3}" height="{h:.1f}" fill="{cc[ci]}" stroke="white" stroke-width="1"/>')
   s.append(f'<text x="{x+(w-3)/2:.1f}" y="125" fill="#52697e" font-size="9" text-anchor="middle">P{wi+1}</text>')
   x+=w
 elif t=='convexhull':
  s.append('<path d="M30 8V114H331" stroke="#a7bccc" fill="none"/>')
  s.append('<polygon points="56,84 100,26 173,29 202,77 168,105" fill="#438baf" fill-opacity=".17" stroke="#3685a4" stroke-width="1.8"/>')
  s.append('<polygon points="153,101 187,48 253,19 315,49 300,91 224,110" fill="#c7955e" fill-opacity=".17" stroke="#b7844d" stroke-width="1.8"/>')
  for x,y in [(64,81),(92,67),(105,34),(142,38),(173,88),(162,74),(198,71)]:s.append(f'<circle cx="{x}" cy="{y}" r="4" fill="#397fa4" stroke="white"/>')
  for x,y in [(179,90),(199,73),(225,44),(256,23),(291,63),(304,53),(258,81)]:s.append(f'<circle cx="{x}" cy="{y}" r="4" fill="#bf8652" stroke="white"/>')
  s.append('<text x="32" y="124" fill="#516a80" font-size="8">Denial rate vs collection rate · grouped peers</text>')
 elif t=='svgstagger':
  s.append('<text x="12" y="20" font-size="11" font-weight="bold" fill="#244457">Resolved denials</text><text x="318" y="20" text-anchor="end" font-size="11" fill="#38576e">73%</text>')
  for i in range(12):
   x=12+i*26
   s.append(f'<rect x="{x}" y="34" width="21" height="29" rx="4" fill="{"#317e76" if i<9 else "#d8e4ec"}"/>')
  s.append('<rect x="12" y="78" width="315" height="38" rx="7" fill="#e5f2fa"/><text x="21" y="93" font-size="10" fill="#365a72">68 of 93 cases resolved</text><text x="21" y="108" font-size="9" fill="#657c8e">Static status rail · optional stagger animation</text>')
 elif t=='routemap':
  s.append('<path d="M25 27L74 17L129 38L175 26L237 40L309 29L316 79L262 97L191 88L129 107L77 92L29 107Z" fill="#e3edf2" stroke="#b7cbd8" stroke-width="1.5"/>')
  for x,y,sz in [(65,72,9),(137,50,7),(215,71,12),(286,46,10)]:
   s.append(f'<circle cx="{x}" cy="{y}" r="{sz}" fill="#4d92a6" opacity=".92" stroke="white" stroke-width="2"/>')
  s.append('<path d="M65 72Q125 10 215 71M65 72Q142 122 286 46M137 50Q216 7 286 46" fill="none" stroke="#ce9365" stroke-width="3" stroke-linecap="round" opacity=".85"/>')
  s.append('<text x="10" y="126" fill="#506c80" font-size="9">Regional clinics → service hubs · aggregate volume</text>')
 elif t=='theme':
  s.append('<rect x="8" y="8" width="157" height="114" rx="8" fill="#fff" stroke="#bfd2de"/>')
  s.append('<rect x="175" y="8" width="157" height="114" rx="8" fill="#202b39"/>')
  for x,c,t in [(17,"#e7eef4","#2f4e60"),(184,"#3c4f65","#edf3f9")]:
   s.append(f'<rect x="{x}" y="21" width="139" height="25" rx="6" fill="{c}"/><text x="{x+9}" y="37" fill="{t}" font-size="11" font-weight="bold">Net collection</text>')
   for j,h in enumerate([27,38,28,47]):s.append(f'<rect x="{x+10+j*31}" y="{111-h}" width="20" height="{h}" rx="2" fill="{"#377f9b" if x<100 else "#8bd7c9"}"/>')
  s.append('<text x="82" y="118" fill="#375a70" font-size="10" text-anchor="middle">Light</text><text x="248" y="118" fill="#e7eff9" font-size="10" text-anchor="middle">Dark</text>')
 elif t=='pagechrome':
  s.append('<rect x="8" y="7" width="324" height="116" rx="8" fill="#e5edf6" stroke="#c7d5e3"/>')
  s.append('<rect x="16" y="15" width="56" height="100" rx="4" fill="#264766"/>')
  for j in range(5):s.append(f'<rect x="25" y="{30+j*14}" width="36" height="4" rx="2" fill="#8baac0"/>')
  for (x,y,w,h) in [(83,16,115,40),(207,16,116,40),(83,64,240,49)]:s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="white" stroke="#c0d2e0"/>')
  s.append('<text x="95" y="32" fill="#547184" font-size="9">Denials</text><text x="95" y="48" fill="#244c67" font-size="14" font-weight="bold">7.8%</text><text x="219" y="32" fill="#547184" font-size="9">Collections</text><text x="219" y="48" fill="#244c67" font-size="14" font-weight="bold">95.4%</text>')
  s.append('<path d="M92 102L119 93L149 97L181 78L218 88L250 77L287 81L317 70" fill="none" stroke="#3f8ba8" stroke-width="2.8"/>')
 elif t=='sequence':
  for i in range(6):
   y=16+i*17
   s.append(f'<text x="6" y="{y+4}" font-size="9" fill="#64748b">C{i+1}</text>')
   for j in range(10):
    fill="#d7e0e9"
    if ((i*3+j*5)%9)<5:fill=["#297d9c","#db9c47","#559079"][j//4]
    s.append(f'<circle cx="{39+j*14}" cy="{y}" r="4.2" fill="{fill}"/>')
   for j in range(7):
    fill=["#297d9c","#db9c47","#559079"][(j+i//2)//3%3]
    s.append(f'<circle cx="{194+j*14}" cy="{y}" r="5.2" fill="{fill}"/>')
   if i in (1,4):s.append(f'<path d="M311 {y-5}l5 5-5 5-5-5z" fill="#b4533e"/>')
  s.append('<text x="39" y="127" font-size="9" fill="#527084">stage coverage</text><text x="202" y="127" font-size="9" fill="#527084">event trace</text><text x="288" y="127" font-size="9" fill="#527084">review</text>')
 elif t=='hoverfocus':
  s.append('<path d="M26 9V111H324" stroke="#b3c7d6" fill="none"/>')
  for x,y,r in [(58,85,6),(79,70,7),(105,92,9),(130,65,11),(170,58,7),(212,82,10),(246,54,8),(275,44,11),(301,35,7)]:
   if x==212:
    s.append(f'<circle cx="{x}" cy="{y}" r="{r+5}" stroke="#d88b62" fill="none" stroke-width="2.7"/><circle cx="{x}" cy="{y}" r="{r}" fill="#df8a5a" stroke="white" stroke-width="1.8"/>')
   else:s.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#438fa9" fill-opacity=".32" stroke="white"/>')
  s.append('<rect x="176" y="17" width="140" height="36" rx="7" fill="white" stroke="#d9a581"/><text x="187" y="32" font-size="10" font-weight="bold" fill="#254861">Harbor Plus</text><text x="187" y="44" font-size="9" fill="#587387">9.7% · 51.5 AR days</text>')
  s.append('<text x="12" y="126" font-size="9" fill="#627b8b">Spotlight one payer · retain all peers</text>')
 elif t=='globe':
  s.append('<circle cx="162" cy="65" r="53" fill="#d8edf3" stroke="#4c87a9" stroke-width="2"/>')
  for i in range(-2,3):
   s.append(f'<ellipse cx="162" cy="65" rx="{max(4,53*(1-.12*abs(i))):.1f}" ry="53" fill="none" stroke="#9bb9c9" stroke-width=".8" opacity=".65" transform="rotate({i*14} 162 65)"/>')
  for yy in [36,55,77,93]:s.append(f'<path d="M110 {yy} Q162 {yy+(65-yy)*.33:.1f} 214 {yy}" stroke="#a9c9d3" fill="none" opacity=".5"/>')
  s.append('<path d="M144 34l12 -9 15 7-7 13 11 13-9 12-19-5-11-16zM182 72l18-4 10 11-8 12-16-4-4-15z" fill="#6a9a93" opacity=".88"/>')
  s.append('<path d="M142 45 Q219 8 192 80" stroke="#d48a56" stroke-width="2.6" fill="none"/><circle cx="142" cy="45" r="4" fill="#c76b44"/><circle cx="192" cy="80" r="4" fill="#c76b44"/>')
  s.append('<text x="235" y="40" font-size="11" font-weight="bold" fill="#254861">Global flow</text><text x="235" y="56" font-size="9" fill="#536e80">3D narrative</text><text x="235" y="70" font-size="9" fill="#536e80">Pair with 2D</text><text x="235" y="84" font-size="9" fill="#536e80">ranked table</text>')
 elif t=='densityheat':
  # Schematic of binned density; rectangles stand in for preaggregated counts.
  colors=['#e7f2f8','#c2e2ed','#9acbdb','#5fa1b9','#2b718f','#164b72']
  for row in range(8):
   for col in range(17):
    peak=4.4*math.exp(-((col-5.2)/3.6)**2-((row-2.2)/2.7)**2)+2.4*math.exp(-((col-12)/3.8)**2-((row-4.2)/1.8)**2)
    idx=min(5,max(0,int(peak +.25*math.sin(row*5+col*2))))
    s.append(f'<rect x="{40+col*16}" y="{8+(7-row)*14}" width="15" height="13" rx="1" fill="{colors[idx]}"/>')
  s.append('<text x="54" y="129" font-size="10" fill="#45627b">Days to payment →</text><text x="9" y="66" font-size="9" fill="#45627b" transform="rotate(-90 9 66)">Amount ($)</text>')
 elif t=='likert':
  cats=['#a84f59','#e59a78','#c5cbd3','#75b4b0','#227f8b']
  data=[[24,19,16,23,18],[8,21,30,28,13],[15,24,12,27,22],[30,20,24,19,7]]
  s.append('<path d="M184 7V120" stroke="#385875" stroke-width="1.5"/>')
  for j,resp in enumerate(data):
   y=17+j*29;x=184-(resp[0]+resp[1]+resp[2]/2)*1.3
   for i,r in enumerate(resp):
    w=r*1.3
    if i==2:
     s.append(f'<rect x="{x:.1f}" y="{y}" width="{w/2:.1f}" height="19" fill="{cats[i]}"/>')
     s.append(f'<rect x="184" y="{y}" width="{w/2:.1f}" height="19" fill="{cats[i]}"/>')
     x=184+w/2
    else:
     s.append(f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="19" fill="{cats[i]}"/>');x+=w
   s.append(f'<text x="8" y="{y+13}" font-size="10" fill="#425974">Q{j+1}</text>')
  s.append('<text x="76" y="128" font-size="9" fill="#63778d">Disagree</text><text x="206" y="128" font-size="9" fill="#63778d">Agree</text>')
 elif t=='voronoi':
  # Deliberately schematic polygon art, independently drawn (not sampled from vendor).
  shape=[('32,18 127,14 114,60 69,73 19,57','#7fc1ca','Practice A'),('127,14 207,14 233,57 172,74 114,60','#efb76b','Practice B'),('207,14 310,18 322,61 264,79 233,57','#98aac8','Practice C'),('19,57 69,73 116,110 27,115 16,95','#89b39d','Payer 1'),('69,73 114,60 172,74 173,122 116,110','#c8a9c9','Payer 2'),('172,74 233,57 264,79 304,113 173,122','#82a4c2','Payer 3'),('264,79 322,61 321,117 304,113','#e29b84','Others')]
  for points,color,label in shape:s.append(f'<polygon points="{points}" fill="{color}" stroke="#ffffff" stroke-width="2"/>')
  for x,y,label in [(66,47,'A'),(172,43,'B'),(271,45,'C'),(66,100,'1'),(144,99,'2'),(223,99,'3')]:s.append(f'<text x="{x}" y="{y}" text-anchor="middle" font-size="14" fill="#243b4e" font-weight="bold">{label}</text>')
 elif t=='upset':
  vals=[64,48,39,35,29,24,20,18,14]
  for i,v in enumerate(vals):
   x=27+i*33
   s.append(f'<rect x="{x}" y="{74-v*.85:.1f}" width="23" height="{v*.85:.1f}" rx="2" fill="#2b7795"/>')
   s.append(f'<text x="{x+11}" y="{70-v*.85:.1f}" font-size="8" fill="#235570" text-anchor="middle">{v}</text>')
  for i in range(len(vals)):
   x=38+i*33
   selected={i%5,(i+2)%5} if i%3!=0 else {i%5}
   pos=sorted(selected)
   if len(pos)>1:s.append(f'<path d="M{x} {86+pos[0]*9}V{86+pos[-1]*9}" stroke="#7aa6b6" stroke-width="2"/>')
   for j in range(5):
    c='#197c8b' if j in selected else '#d5e3ea'
    s.append(f'<circle cx="{x}" cy="{86+j*9}" r="3.8" fill="{c}"/>')
 elif t=='survival':
  s.append('<path d="M29 12V113H324" fill="none" stroke="#9fb5c4"/>')
  for k,(c,decay) in enumerate([('#2681a0',.026),('#c18a46',.017),('#8d7baa',.011)]):
   pts=[]
   for j in range(11):
    x=29+j*28.8;y=15+91*(1-math.exp(-decay*j*10))
    pts.append((x,y))
   path=f'M{pts[0][0]:.1f},{pts[0][1]:.1f}'
   for x,y in pts[1:]:path+=f' H{x:.1f} V{y:.1f}'
   s.append(f'<path d="{path}" fill="none" stroke="{c}" stroke-width="2.4"/>')
  s.append('<text x="7" y="20" font-size="8" fill="#4a6375">100%</text><text x="9" y="111" font-size="8" fill="#4a6375">0%</text><text x="234" y="127" font-size="9" fill="#4a6375">Days since claim</text>')
 elif t=='portfolio':
  s.append('<path d="M22 7V113H330" fill="none" stroke="#afc2ce"/>')
  for x,y,r,label,c in [(50,97,7,'C','#4f8f9e'),(85,76,10,'B','#4f8f9e'),(121,54,9,'A','#4f8f9e'),(168,73,8,'G','#c59d5d'),(217,40,14,'D','#c59d5d'),(274,86,10,'F','#927cb4'),(307,62,9,'E','#927cb4')]:
   s.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" fill-opacity=".8" stroke="white" stroke-width="1.5"/><text x="{x}" y="{y+3}" fill="white" text-anchor="middle" font-size="9">{label}</text>')
  s.append('<path d="M21 94L82 78L149 64L213 42L308 20" stroke="#8fa6b8" stroke-dasharray="4 4" fill="none"/>')
  s.append('<text x="170" y="125" font-size="9" fill="#516d7f">Cost →</text><text x="29" y="13" font-size="8" fill="#516d7f">Value ↑</text>')
 elif t=='forecastfan':
  # Original data-design schematic: calibrated interval shape with actual history.
  s.append('<path d="M24 9V116H328" fill="none" stroke="#9ab1c2" stroke-width="1"/>')
  s.append('<path d="M162 9V116" stroke="#b7c5cd" stroke-dasharray="3 4"/>')
  s.append('<path d="M164 50 C202 35 232 27 270 21 L324 7 L324 111 C267 113 224 96 164 70Z" fill="#b1d6dd" opacity=".9"/>')
  s.append('<path d="M164 54 C210 41 252 38 324 33 L324 86 C252 87 210 72 164 65Z" fill="#6ca6b7" opacity=".73"/>')
  s.append('<path d="M26 85 L48 77 L68 79 L89 65 L109 59 L131 67 L164 60" fill="none" stroke="#cf824d" stroke-width="2.8"/>')
  s.append('<path d="M164 60 C210 56 264 56 324 57" fill="none" stroke="#155e79" stroke-width="2.6" stroke-dasharray="5 3"/>')
  s.append('<text x="179" y="20" font-size="9" fill="#456677">90% interval</text><text x="175" y="82" font-size="8" fill="#2d6475">50%</text><text x="22" y="128" font-size="9" fill="#537085">Actual</text><text x="225" y="128" font-size="9" fill="#537085">Forecast</text>')
 elif t=='statement':
  rows=[('Opening AR','4.30M',244,False),('Gross charges','+1.75M',150,False),('Adjustments','−0.50M',46,False),('Net charges','+1.25M',119,True),('Collections','−1.13M',102,False),('Closing AR','4.42M',254,True)]
  for i,(lbl,val,bar,tot) in enumerate(rows):
   y=9+i*20
   s.append(f'<rect x="10" y="{y}" width="318" height="18" rx="3" fill="{ "#e3f0f4" if tot else ("#f4f7f9" if i%2==0 else "#ffffff")}"/>')
   s.append(f'<text x="17" y="{y+13}" font-size="10" font-weight="{700 if tot else 400}" fill="#334e64">{lbl}</text>')
   s.append(f'<text x="174" y="{y+13}" font-size="10" font-weight="{700 if tot else 400}" fill="#24455b">{val}</text>')
   s.append(f'<rect x="240" y="{y+6}" width="{min(84,bar/3):.1f}" height="6" rx="3" fill="{ "#258e8d" if tot else "#7babbc"}"/>')
 elif t=='periodkpi':
  for i,(lbl,val,delta,col) in enumerate([('Collections','$6.35M','+3.8%','#23877a'),('Denial rate','7.55%','−0.35 pp','#23877a')]):
   x=12+i*161
   s.append(f'<rect x="{x}" y="9" width="154" height="110" rx="9" fill="white" stroke="#c6dce6"/>')
   s.append(f'<text x="{x+10}" y="27" font-size="11" fill="#46647c">{lbl}</text>')
   s.append(f'<text x="{x+10}" y="59" font-size="22" font-weight="bold" fill="#24465c">{val}</text>')
   s.append(f'<rect x="{x+10}" y="71" width="110" height="20" rx="8" fill="#def2ec"/>')
   s.append(f'<text x="{x+17}" y="85" font-size="11" fill="{col}">{delta} favorable</text>')
   s.append(f'<text x="{x+10}" y="108" font-size="8" fill="#59788d">Jan 1–Nov 11 vs PY</text>')
 elif t=='cumgap':
  s.append('<path d="M24 9V112H325" fill="none" stroke="#adc2d0" stroke-width="1"/>')
  current=[91,86,84,77,70,65,52,46,37,30,18]
  prior=[94,89,80,75,69,58,54,50,47,41,33]
  x=lambda i:27+i*29
  c=' '.join(f'{"L" if i else "M"}{x(i)},{y}' for i,y in enumerate(current))
  q=' '.join(f'{"L" if i else "M"}{x(i)},{y}' for i,y in enumerate(prior))
  rev=' '.join(f'L{x(i)},{prior[i]}' for i in range(10,-1,-1))
  s.append(f'<path d="{c} {rev}Z" fill="#7baec3" opacity=".35"/>')
  s.append(f'<path d="{c}" fill="none" stroke="#187b9d" stroke-width="2.8"/>')
  s.append(f'<path d="{q}" fill="none" stroke="#d69055" stroke-width="2.5" stroke-dasharray="6 3"/>')
  s.append('<text x="27" y="126" font-size="9" fill="#50718a">Jan</text><text x="292" y="126" font-size="9" fill="#50718a">Nov 11</text><text x="192" y="18" font-size="10" fill="#1b698d">CY</text><text x="234" y="18" font-size="10" fill="#a36e3e">PY</text>')
 elif t=='corrmatrix':
  cs=['#c96d55','#e6b0a4','#f4f7fa','#9bc2d1','#246f91']
  vals=[[1,.72,.47,.59,.35,-.61],[.72,1,.54,.61,.27,-.57],[.47,.54,1,.64,.56,-.4],[.59,.61,.64,1,.79,-.67],[.35,.27,.56,.79,1,-.4],[-.61,-.57,-.4,-.67,-.4,1]]
  for i in range(6):
   for j in range(6):
    if i<j:continue
    v=vals[i][j];ci=0 if v<-.6 else 1 if v<-.25 else 2 if v<.25 else 3 if v<.6 else 4
    x=40+j*44;y=9+i*19
    s.append(f'<rect x="{x}" y="{y}" width="41" height="17" rx="2" fill="{cs[ci]}"/>')
    s.append(f'<text x="{x+20}" y="{y+12}" text-anchor="middle" font-size="9" fill="{ "white" if abs(v)>.6 else "#37516a" }">{v:+.1f}</text>')
  s.append('<text x="38" y="128" fill="#46627b" font-size="10">Pairs computed within payer · n=36</text>')
 elif t=='chord':
  import math as _m
  cx,cy=164,67
  nodes=[(-140,-99,'#347f9f'),(-95,-54,'#69a38e'),(-50,-10,'#c49a6f'),(-5,35,'#7e8fb3'),(41,81,'#4789aa'),(87,127,'#8cac83'),(133,173,'#bc80a2'),(179,220,'#d9aa72')]
  for j,(st,en,col) in enumerate(nodes):
   a=_m.radians(st);b=_m.radians(en);rad=52
   x1=cx+rad*_m.cos(a);y1=cy+rad*_m.sin(a)
   x2=cx+rad*_m.cos(b);y2=cy+rad*_m.sin(b)
   s.append(f'<path d="M{x1:.1f},{y1:.1f} A{rad},{rad} 0 0 1 {x2:.1f},{y2:.1f}" stroke="{col}" stroke-width="9" fill="none"/>')
  for si,ti,v in [(0,4,5),(0,6,4),(1,4,3),(1,5,6),(2,7,6),(3,6,7),(3,5,4),(2,4,3),(0,7,3)]:
   a=_m.radians(sum(nodes[si][:2])/2);b=_m.radians(sum(nodes[ti][:2])/2)
   x1=cx+46*_m.cos(a);y1=cy+46*_m.sin(a);x2=cx+46*_m.cos(b);y2=cy+46*_m.sin(b)
   s.append(f'<path d="M{x1:.1f},{y1:.1f} Q{cx},{cy} {x2:.1f},{y2:.1f}" stroke="{nodes[si][2]}" stroke-opacity=".43" stroke-width="{v}" fill="none"/>')
  s.append('<text x="235" y="26" fill="#355e78" font-size="10">Market</text><text x="235" y="41" fill="#355e78" font-size="10">× Tour</text><text x="235" y="56" fill="#355e78" font-size="10">style</text><text x="235" y="98" fill="#6b7e91" font-size="9">Exact values →</text><text x="235" y="113" fill="#6b7e91" font-size="9">Matrix fallback</text>')
 elif t=='hierarchy':
  vals=[('Eligibility',.95),('Authorization',.76),('Coding',.67),('Timely filing',.49)]
  for i,(label,v) in enumerate(vals):
   y=11+i*29
   s.append(f'<text x="9" y="{y+12}" font-size="10" fill="#395b71">{label}</text><rect x="108" y="{y}" width="{205*v}" height="17" rx="3" fill="#3b92a4"/><text x="{114+205*v:.0f}" y="{y+12}" font-size="9" fill="#355b70">›</text>')
  s.append('<text x="10" y="128" font-size="9" fill="#667f8c">Click category → sub-causes · 6,100 total</text>')
 elif t=='allocation':
  names=['Eligibility','Authorization','Coding','Timely']
  base=[3,2,3,2];alt=[4,3,2,1]
  for i,n in enumerate(names):
   y=12+i*29;s.append(f'<text x="6" y="{y+13}" font-size="10" fill="#385a6d">{n}</text>')
   s.append(f'<rect x="111" y="{y+2}" width="{base[i]*27}" height="8" rx="2" fill="#a6b9ca"/><rect x="111" y="{y+12}" width="{alt[i]*27}" height="9" rx="2" fill="#20879f"/><text x="{123+alt[i]*27}" y="{y+19}" font-size="9" fill="#3b5364">{alt[i]} u</text>')
  s.append('<text x="9" y="129" font-size="9" fill="#567489">Budget conserved: Σ=10 units</text>')
 elif t=='duallabel':
  for i,(v,l,col) in enumerate([(52,'+3.4%','#087a58'),(75,'+8.2%','#087a58'),(43,'-4.8%','#af4b39'),(67,'+5.3%','#087a58')]):
   x=35+i*75; y=125-v
   s.append(f'<rect x="{x}" y="{y}" width="45" height="{v}" rx="3" fill="#387d96"/><text x="{x+22}" y="{y-20}" text-anchor="middle" font-size="11" fill="#26374a" font-weight="bold">${v*5}k</text><text x="{x+22}" y="{y-8}" text-anchor="middle" font-size="10" fill="{col}">{l}</text>')
 elif t=='microcards':
  for i in range(3):
   x=8+i*110;s.append(f'<rect x="{x}" y="6" width="104" height="120" rx="7" fill="#fff" stroke="#dbe5ef"/><text x="{x+8}" y="24" font-size="10" fill="#5d7183">Payer {i+1}</text><text x="{x+8}" y="47" font-size="17" font-weight="bold" fill="#163c53">${[4.7,3.2,2.8][i]:.1f}M</text>')
   pp=[(11,97),(25,81),(40,85),(55,68),(70,65),(87,59)]; s.append('<polyline fill="none" stroke="#27849c" stroke-width="2.4" points="'+' '.join(f'{x+a},{b+(i*3)}' for a,b in pp)+'"/>')
 elif t=='quadrant':
  s+=['<rect x="22" y="9" width="143" height="52" fill="#e3f0e9"/><rect x="165" y="9" width="153" height="52" fill="#f9dfd9"/><rect x="22" y="61" width="143" height="59" fill="#f6ebdb"/><rect x="165" y="61" width="153" height="59" fill="#f2e7c9"/>','<path d="M165 9V120M22 61H318" stroke="#88a1ae" stroke-dasharray="4 4"/>']
  for x,y,sz in [(51,91,6),(103,44,10),(190,88,7),(231,38,14),(272,25,11),(152,79,9),(81,106,8)]:s.append(f'<circle cx="{x}" cy="{y}" r="{sz}" fill="#277f9c" fill-opacity=".72" stroke="white"/>')
 elif t=='butterfly':
  for i,(a,b) in enumerate([(98,111),(87,102),(69,79),(53,59),(32,48)]):
   y=10+i*23;s.append(f'<rect x="{170-a}" y="{y}" width="{a}" height="14" rx="2" fill="#2e8aa1"/><rect x="170" y="{y}" width="{b}" height="14" rx="2" fill="#e4a25d"/>')
  s.append('<path d="M170 5V123" stroke="#637c8b" stroke-width="1.5"/><text x="83" y="131" fill="#526d7a" font-size="10">Region A</text><text x="212" y="131" fill="#526d7a" font-size="10">Region B</text>')
 elif t=='streamgraph':
  import math
  xs=[15+i*30 for i in range(11)];vals=[[13+3*math.sin(i*.4+j*.9)+3*j for i in range(11)] for j in range(4)];scale=1.5
  colors=['#33869e','#77b5b3','#dba66e','#ab88a9']
  for j in range(4):
   u=[];v=[]
   for i,x in enumerate(xs):
    total=sum(vals[k][i] for k in range(4));bottom=68+total*scale/2-sum(vals[k][i] for k in range(j))*scale;top=bottom-vals[j][i]*scale
    u.append(f'{x},{top:.1f}');v.append(f'{x},{bottom:.1f}')
   s.append('<polygon points="'+' '.join(u+list(reversed(v)))+'" fill="'+colors[j]+'" fill-opacity=".90" stroke="white" stroke-width=".5"/>')
 elif t=='signedconvergence':
  for y,g,l in [(43,27,19),(99,14,25)]:
   gn=max(g-l,0);ln=max(l-g,0)
   s.append(f'<path d="M35 {y-g} C100 {y-g} 230 {y-gn} 310 {y-gn} L310 {y}H35Z" fill="#267b85"/><path d="M35 {y+l} C100 {y+l} 230 {y+ln} 310 {y+ln} L310 {y}H35Z" fill="#bf7951"/><path d="M35 {y}H310" stroke="#536779"/>')
  s.append('<text x="35" y="12" font-size="10" fill="#536779">Gross</text><text x="290" y="12" font-size="10" fill="#536779">Net</text>')
 elif t=='localfilter':
  s.append('<rect x="15" y="10" width="310" height="112" rx="7" fill="white" stroke="#ccdce3"/><text x="25" y="29" font-size="12" font-weight="bold" fill="#17354a">Exception detail</text><rect x="245" y="16" width="66" height="18" rx="4" fill="#e9f4fb"/><text x="255" y="29" font-size="10" fill="#17354a">Filter (1)</text>')
  for y in [43,61,79,97]:s.append(f'<path d="M25 {y}H315" stroke="#cbdbe4"/><rect x="25" y="{y+4}" width="62" height="7" fill="#a6c6cf"/><rect x="130" y="{y+4}" width="50" height="7" fill="#d8e5e8"/>')
  s.append('<rect x="202" y="36" width="110" height="57" rx="5" fill="#f0f6f9" stroke="#9cb0bd"/><text x="211" y="51" font-size="10" fill="#17354a">This visual only</text><text x="211" y="70" font-size="10" fill="#17354a">☑ Exception</text>')
 elif t=='segmentbridge':
  for row in range(3):
   for k,(a,b) in enumerate([[(0,30),(30,38),(38,33),(0,33)],[(0,18),(18,28),(28,24),(0,24)],[(0,12),(12,10),(10,9),(0,9)]][row]):
    x=70+k*65;y=38+row*42;scale=.8;s.append(f'<rect x="{x}" y="{y-max(a,b)*scale}" width="28" height="{max(1,abs(b-a)*scale)}" fill="{("#526b84" if k in [0,3] else "#168174" if b>=a else "#b95639")}"/>')
   s.append(f'<text x="7" y="{32+row*42}" font-size="10">{["Total","North","South"][row]}</text>')
 elif t=='variantcompare':
  for row,labels in enumerate([['Receive','Check','Post','Close'],['Receive','Check','Fix','Check','Close']]):
   y=30+row*65
   for k,label in enumerate(labels):
    x=12+k*65;s.append(f'<rect x="{x}" y="{y}" width="55" height="25" rx="5" fill="{"#f6dcc9" if label=="Fix" else "#c5e3e5"}"/><text x="{x+27}" y="{y+16}" font-size="9" text-anchor="middle">{label}</text>')
    if k: s.append(f'<path d="M{x-10} {y+12}h9" stroke="#7894a1"/>')
 elif t=='beeswarm29':
  s.append('<path d="M25 105H320" stroke="#a8b9c7"/><path d="M130 18V100" stroke="#ad733e" stroke-dasharray="4 3"/><text x="134" y="16" font-size="10">Mean</text>')
  for x,y in [(45,62),(65,62),(74,49),(82,72),(84,57),(96,42),(98,66),(106,82),(110,54),(119,67),(125,49),(137,62),(149,70),(156,54),(172,62),(194,62),(226,62),(293,62)]:s.append(f'<circle cx="{x}" cy="{y}" r="5" fill="#247f91"/>')
  s.append('<text x="25" y="120" font-size="10">0h</text><text x="299" y="120" font-size="10">60h</text>')
 elif t=='trajectory29':
  s.append('<path d="M30 10V112H325" fill="none" stroke="#b8c9d1"/><polyline points="290,25 255,34 205,34 144,51 98,81 150,94 187,88 162,106" fill="none" stroke="#88a6b4" stroke-width="2"/>')
  for i,(x,y) in enumerate([(290,25),(255,34),(205,34),(144,51),(98,81),(150,94),(187,88),(162,106)]):s.append(f'<circle cx="{x}" cy="{y}" r="4" fill="#247f91"/><text x="{x}" y="{y-7}" font-size="9" text-anchor="middle">{i+1}</text>')
 elif t=='quantile02':
  s.append('<path d="M22 108H318" stroke="#97aab8"/><path d="M183 10V108" stroke="#b65d3f" stroke-dasharray="4 3"/><text x="190" y="16" font-size="10">SLA</text>')
  for i,n in enumerate([1,2,4,5,3,2,2,1]):
   for k in range(n):s.append(f'<circle cx="{38+i*34}" cy="{99-k*15}" r="6" fill="{"#167d85" if i<5 else "#b65d3f"}"/>')
 elif t=='serpentine02':
  pts=[(32+(i%4 if i//4%2==0 else 3-i%4)*91,22+i//4*42) for i in range(12)]
  s.append('<polyline points="'+' '.join(f'{x},{y}' for x,y in pts)+'" fill="none" stroke="#9aadb9" stroke-width="2"/>')
  for i,(x,y) in enumerate(pts):s.append(f'<circle cx="{x}" cy="{y}" r="11" fill="{"#167d85" if i<7 else "#b65d3f" if i==7 else "#758a9a"}"/><text x="{x}" y="{y+4}" text-anchor="middle" font-size="10" fill="white">{i+1}</text>')
 elif t=='glass':
  s.append('<rect x="7" y="7" width="326" height="117" rx="11" fill="#1b3754"/>')
  for x,y,r,c in [(41,84,72,"#287994"),(277,22,77,"#bc5480"),(204,105,63,"#5472bf")]:s.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity=".35"/>')
  for x,y,w,h in [(20,16,98,100),(129,16,190,44),(129,69,190,47)]:
   s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="white" fill-opacity=".18" stroke="white" stroke-opacity=".55"/>')
  s.append('<text x="36" y="36" fill="white" font-size="10">KPI card</text><text x="34" y="66" fill="white" font-size="23" font-weight="bold">97.1%</text><path d="M142 44l25 -10 25 8 25 -10 25 6 40 -8" fill="none" stroke="#e7f2ff" stroke-width="3"/>')
 s.append('</svg>');return ''.join(s)

styles='''
:root{--ink:#14243a;--muted:#52687b;--navy:#15385b;--line:#d6e3ef;--sky:#edf5fd;--back:#edf2f7;--blue:#176fa5;--green:#e5f6ed;--purple:#f0eafa;--amber:#fff1d9}
*{box-sizing:border-box} body{margin:0;background:var(--back);font:15px/1.55 system-ui,-apple-system,Segoe UI,Arial;color:var(--ink)}
main{max-width:1440px;margin:30px auto;padding:35px 40px 70px;background:#fff;border-radius:16px;box-shadow:0 8px 60px rgba(16,30,50,.07)}h1{font-size:clamp(28px,3.5vw,44px);line-height:1.12;margin:12px 0} h2{font-size:24px;margin:42px 0 9px} h3{margin:4px 0 10px;font-size:18px}p{margin:8px 0}a{color:#10689e;text-decoration:none}a:hover{text-decoration:underline} .meta,.sub,.muted{color:var(--muted)}.meta{font-size:12px;letter-spacing:.08em;text-transform:uppercase}.hero{background:linear-gradient(110deg,#133754 5%,#1d607b 90%);color:#fff;border-radius:15px;padding:30px;position:relative;overflow:hidden}.hero p{max-width:900px;opacity:.86}.stats{display:flex;flex-wrap:wrap;gap:10px;margin:22px 0 4px}.stat{display:inline-flex;align-items:center;gap:8px;color:#fff;border:1px solid #ffffff55;background:#ffffff15;border-radius:99px;padding:6px 12px;font-size:13px}.stat strong{font-size:20px}
.panel{border:1px solid var(--line);border-radius:12px;background:#fff;padding:18px}.note{border-left:5px solid #3284b3;padding:15px 20px;background:#edf6fe;border-radius:5px;margin:22px 0}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(290px,1fr));gap:16px}.focus{background:#f3f9ff;border:1px solid #cbe2f2;border-radius:12px;padding:16px}.tile{border:1px solid var(--line);border-radius:12px;overflow:hidden;background:#fff;display:flex;flex-direction:column}.tile img{max-width:100%}.tile .vis{padding:12px 14px 0}.tile .body{padding:0 17px 17px;flex:1}.label{display:inline-block;font-size:11px;font-weight:700;text-transform:uppercase;letter-spacing:.04em;color:#56778d}.chips{display:flex;flex-wrap:wrap;gap:6px;margin:12px 0}.chip{display:inline-flex;border-radius:30px;padding:3px 10px;background:#eaf1f6;font-size:11px;font-weight:650}.chip.A{background:#dff2e7;color:#236744}.chip.B{background:#f9eacf;color:#7e5512}.chip.C{background:#ffebeb;color:#a23d3d}.chip.code{background:#e1eafd;color:#335b97}.tiny{font-size:12px;color:var(--muted)}.tiny strong{color:var(--ink)}.ctrl{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin:17px 0}.ctrl input,.ctrl select{font:inherit;padding:10px 11px;border:1px solid #bdd1df;border-radius:8px;background:#fff;min-width:180px}.ctrl input{flex:2}.tab{overflow:auto;border:1px solid var(--line);border-radius:12px;max-height:580px}.tab table{border-collapse:collapse;width:100%;font-size:12px;min-width:1040px}.tab th,.tab td{padding:11px;border-bottom:1px solid #e1eaf0;text-align:left;vertical-align:top}.tab th{position:sticky;top:0;background:#eaf3fa;z-index:2;color:#314c64}.tab tr:hover{background:#f5f9fc}.foot{margin-top:50px;padding-top:18px;border-top:1px solid var(--line)}code{background:#eff5f8;padding:2px 4px;border-radius:3px} .links{display:flex;gap:9px;flex-wrap:wrap;margin-top:12px}.link{background:#e9f4fb;border-radius:8px;padding:8px 12px;font-size:12px;font-weight:650}.creator{border:1px solid var(--line);border-radius:12px;padding:17px}.creator p{font-size:13px}.creator strong{color:#28445c} .alert{border-left:4px solid #b7843d;background:#fff9eb;padding:13px 16px;margin-top:17px;border-radius:5px}.priority{font-size:12px;background:#133d64;color:#fff;padding:4px 7px;border-radius:6px}
@media(max-width:700px){main{padding:18px;margin:0}.hero{padding:21px}.grid{grid-template-columns:1fr}}
'''
old=J['patterns'][:-len(J['latest_additions']['patterns_added'])];new=J['patterns'][-len(J['latest_additions']['patterns_added']):]
parts=[f'<!doctype html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Power BI UX Pattern Toolbox · {len(J["patterns"])} patterns</title><style>',styles,'</style></head><body><main>']
parts.append(f'''<section class="hero"><div class="meta" style="color:#a9cfef">Agentic BI Delivery / Power BI UX Toolbox · Reviewed {e(J['reviewed'])}</div><h1>Power BI Visual UX Catalog</h1><p>Reusable visual patterns, creator references, faithful-but-independent implementation routes, project-fit decisions, licensing and acceptance risks. Designed to keep appearance subordinate to the analytical decision.</p><div class="stats"><span class="stat"><strong>{len(J['patterns'])}</strong> patterns</span><span class="stat"><strong>{len(J['influencers'])}</strong> creators and source teams</span><span class="stat"><strong>{len(J['technique_atoms'])}</strong> technique atoms</span><span class="stat"><strong>{len(new)}</strong> new patterns</span><span class="stat"><strong>{len(new)}</strong> schematic previews</span></div></section>''')
parts.append('''<div class="note"><strong>Interpretation:</strong> A/B/C are research-based fit judgments, not Desktop-tested component certifications. Check preview feature status in your target Power BI build. Certain SVG discoveries are native-image composition: individual drawn marks do not cross-filter a Power BI report. Always provide numeric labels, keyboard-accessible slicers and a static/reduced-motion variant. Drawn gallery miniatures are independent schematics, not creator screenshots. All RCM examples use fictional data.</div>''')
parts.append('<div class="focus" style="margin-top:16px"><div class="label">Latest findings · '+e(J['reviewed'])+'</div><h3>New: cumulative SLA curves and portable native style presets</h3><p>'+e(J['latest_additions']['summary'])+'</p><p><a href="PowerBI_UX_Dec13_Compare_Demo.html">Open cumulative SLA comparison ↗</a> · <a href="PowerBI_UX_Dec13_Recipe.md">Research / implementation notes ↗</a></p></div>')
parts.append('<h2>Previous research · November 4 · preserve information, then add style</h2>')
parts.append('''<div class="grid">
<div class="focus"><div class="label">Kerry Kolosko · data-density fidelity</div><h3>A scatterplot may hide thousands of observations</h3><p>A pleasing point cloud can use high-density sampling that obscures concentration. Our new count-preserving bins turn each cell into an exact transaction count, tested against synthetic reconciliation. Prefer a compact Native Matrix or Deneb rect when the question is where most records occur.</p><a href="https://kerrykolosko.com/a-matter-of-scatter/">Creator source ↗</a></div>
<div class="focus"><div class="label">r42 · survey sentiments</div><h3>Centered Likert with a neutral split</h3><p>For Fabric cutover or report-adoption readiness, a diverging five-response chart compares positive vs negative answers. Original n and skipped answers must remain visible; our independent Deneb starter is a functional alternative to the certified paid vendor visual.</p><a href="https://r42.ca/power-bi-visuals/likert">Visual features ↗</a></div>
<div class="focus"><div class="label">r42 · visual storytelling</div><h3>Organic Voronoi composition, with a precision fallback</h3><p>Irregular polygon treemaps draw attention, but do not improve precise amount comparisons. Prefer a sorted native bar for operational reporting. r42's certified visual is subscription-based after the trial; proprietary implementation is not bundled.</p><a href="https://r42.ca/articles/polygon-treemap">Vendor gallery / license ↗</a></div>
</div>''')
parts.append(f'<h2>New pattern gallery · {len(new)} visual directions</h2><p class="sub">Independent schematic previews used for comparing implementation choices and project suitability—not cloned artwork.</p><div class="grid">')
for i in new:
 parts.append('<article class="tile"><div class="vis">'+preview(i.get('preview'))+'</div><div class="body">')
 parts.append(f'<div class="label">{e(i["id"])} · {e(i["inspired_by"])}</div><h3>{e(i["pattern"])}</h3>')
 parts.append(f'<div class="chips"><span class="chip {e(i["production_fit"])}">Production fit {e(i["production_fit"])}</span><span class="chip">{e(i["duplicate"])} duplication</span><span class="chip code">{e(i.get("priority"))} priority</span></div>')
 parts.append(f'<p><strong>Best use:</strong> {e(i["best_use"])}</p><p class="tiny"><strong>Project use:</strong> {e(i["project_example"])}</p><p class="tiny"><strong>Risk:</strong> {e(i["risk"])}</p>')
 parts.append(f'<p class="tiny"><strong>Status:</strong> {e(i.get("implementation_status"))}</p><div class="links"><a class="link" href="{e(i["source_url"])}">Source / recipe ↗</a></div></div></article>')
parts.append('</div>')
parts.append('<h2>Priority matrix · risk-aware comparative assessment</h2><div class="tab"><table><thead><tr><th>Rank</th><th>Pattern</th><th>Business impact<br>(1–5)</th><th>Reuse<br>(1–5)</th><th>Build complexity<br>(1–5)</th><th>Decision</th><th>Why</th></tr></thead><tbody>')
for i in J['toolbox_candidate_ranking']:
 parts.append('<tr>'+''.join(f'<td>{e(y)}</td>' for y in [i['rank'],i['name'],i['business_impact'],i['build_reuse'],i['complexity'],i['priority'],i['reason']])+'</tr>')
parts.append('</tbody></table></div><p class="tiny">Scores are analyst judgments, not measured benchmarks. Complexity 5 = hardest. Evidence status is recorded at pattern level.</p>')
parts.append('<h2>Complete searchable catalog</h2><p class="sub">Use independent filters: implementation family, comparison intent and technique category. This prevents confusing what a chart answers with how it is rendered.</p>')
parts.append('<div class="ctrl"><input id="q" placeholder="Search: denial, Deneb, KPI, payer, matrix …" aria-label="Search patterns"><select id="fit"><option value="">All production tiers</option><option value="A">A — production candidates</option><option value="B">B — situational</option><option value="C">C — storytelling</option></select>')
for select_id,label,vals in [('family','All implementation families',[x['label'] for x in J['classification_schema']['implementation_families']]),('comparison','All comparison types',J['classification_schema']['comparison_types']),('technique','All technique classes',J['classification_schema']['technique_classes'])]:
 parts.append('<select id="'+select_id+'"><option value="">'+e(label)+'</option>')
 for v in vals:parts.append('<option value="'+e(v)+'">'+e(v)+'</option>')
 parts.append('</select>')
parts.append('</div><div class="tab"><table id="patt"><thead><tr><th>ID</th><th>Pattern / origin</th><th>Build route</th><th>Duplicate</th><th>Fit</th><th>Best for</th><th>Project use</th><th>Watch-outs</th></tr></thead><tbody>')
for i in J['patterns']:
 content=[f'<code>{e(i["id"])}</code>',f'<strong>{e(i["pattern"])}</strong><br><span class="tiny">{e(i["inspired_by"])}</span>',e(i['build']),e(i['duplicate']),f'<span class="chip {e(i["production_fit"])}">{e(i["production_fit"])}</span>',e(i['best_use']),e(i['project_example']),e(i['risk'])]
 parts.append(f'<tr data-fit="{e(i["production_fit"])}" data-families="{e("||".join(i.get("implementation_families",[])))}" data-comparisons="{e("||".join(i.get("comparison_types",[])))}" data-techniques="{e("||".join(i.get("technique_classes",[])))}" data-text="{e(" ".join(map(str,i.values())).lower())}">'+''.join(f'<td>{cell}</td>' for cell in content)+'</tr>')
parts.append('</tbody></table></div><p class="tiny" id="count"></p>')
parts.append('<h2>Technique atoms · searchable reusable mechanisms</h2><p class="sub">A technique atom is a reproducible construction step, not a dashboard screenshot. Video timestamps should be added only after direct transcript/frame verification.</p><div class="ctrl"><input id="tipq" placeholder="Search: error bars, SVG, sorting, dynamic axis, theme…" aria-label="Search technique atoms"></div><div class="tab"><table id="tips"><thead><tr><th>ID / creator</th><th>Mechanism</th><th>Starts from</th><th>What it creates</th><th>Used in</th><th>Project fit</th></tr></thead><tbody>')
for t in J['technique_atoms']:
 x=[f'<code>{e(t["id"])}</code><br><span class="tiny">{e(t["creator"])}</span>',f'<strong>{e(t["name"])}</strong><br><span class="tiny">'+e(' · '.join(t.get('mechanism',[])))+'</span>',e(t.get('starts_from','')),e(t.get('effect','')),e(', '.join(t.get('reusable_with',[]))),e(t.get('project_uses',''))]
 parts.append(f'<tr data-tiptext="{e(" ".join(map(str,t.values())).lower())}">'+''.join(f'<td>{cell}</td>' for cell in x)+'</tr>')
parts.append('</tbody></table></div><p class="tiny" id="tipcount"></p>')
parts.append('<h2>Creator watchlist · reproducibility first</h2><div class="grid">')
for i in J['influencers']:
 parts.append(f'<div class="creator"><h3>{e(i["name"])}</h3><p><strong>Style:</strong> {e(i["style"])}</p><p><strong>Why:</strong> {e(i["why_watch"])}</p><p><strong>Can duplicate?</strong> {e(i["duplication"])}</p><div class="links"><a class="link" href="{e(i["source"])}">Source ↗</a>'+(f'<a class="link" href="{e(i["asset"])}">Source assets ↗</a>' if i.get('asset') else '')+'</div></div>')
parts.append('</div>')
parts.append('<h2>Component-authoring stack · updated options</h2><div class="grid">')
for tool in J['component_authoring_tools']:
 parts.append(f'<article class="creator"><div class="label">{e(tool["type"])} · {e(tool["license"])} upstream</div><h3>{e(tool["name"])}</h3><p>{e(tool["what"])}</p><p><strong>Toolbox use:</strong> {e(tool["use"])}</p><p class="tiny"><strong>Verification:</strong> {e(tool["status"])}</p><a href="{e(tool["source"])}">Source / license ↗</a></article>')
parts.append('</div>')
parts.append('<h2>Implementation and governance</h2><div class="grid"><div class="panel"><h3>Layer 1 · Visual decision pattern</h3><p>'+e(J['governance']['layer1'])+'</p></div><div class="panel"><h3>Layer 2 · Reusable tool components</h3><p>'+e(J['governance']['layer2'])+'</p></div><div class="panel"><h3>Layer 3 · Project binding</h3><p>'+e(J['governance']['layer3'])+'</p></div></div>')
parts.append('<div class="alert"><strong>Do not equate reproducible with certified for production.</strong> HTML visual interactivity may not propagate back to Power BI filters; Secure and Regular editions differ. Deneb is certified, but source Vega specs still require performance and accessibility review. GPL-3.0 custom visuals have redistribution compliance obligations. Never claim a screenshot recreation is a tested PBIX.</div>')
parts.append('<h2>Reusable file/toolbox components</h2><p class="sub">Companion links below resolve after extracting the complete toolbox ZIP; the standalone HTML is a catalog and does not contain these files.</p><div class="grid">')
for x in J['prototype_assets']:
 parts.append(f'<div class="panel"><h3>{e(x["path"])}</h3><p>{e(x["use"])}</p><p class="tiny">Status: {e(x["status"])}</p><a href="{e(x["path"])}">Open companion file ↗</a></div>')
parts.append('</div><h2>Source links</h2><div class="grid">')
for x in J['sources']:
 parts.append(f'<p class="panel"><a href="{e(x["url"])}">{e(x["name"])}</a></p>')
parts.append('</div><div class="foot"><p class="tiny">Internal design sketches and usage recommendations are original synthesis. The project does not bundle external creators’ artwork. Attribution + licensing applies to upstream code/specs; verify per-file licenses before redistribution. Live-source conclusions reviewed '+e(J['reviewed'])+'.</p></div>')
parts.append("""<script>
const q=document.getElementById('q'), fit=document.getElementById('fit');
const family=document.getElementById('family'),comparison=document.getElementById('comparison'),technique=document.getElementById('technique');
const rows=[...document.querySelectorAll('#patt tbody tr')];
function hasTerm(s,v){return !v||s.split('||').includes(v)}
function filterRows(){let n=0;for(const r of rows){
 const pass=r.dataset.text.includes(q.value.toLowerCase())&&(!fit.value||r.dataset.fit===fit.value)
 &&hasTerm(r.dataset.families,family.value)&&hasTerm(r.dataset.comparisons,comparison.value)&&hasTerm(r.dataset.techniques,technique.value);
 r.style.display=pass?'':'none';if(pass)n++;
 }document.getElementById('count').textContent=n+' of '+rows.length+' patterns shown.'}
[q,fit,family,comparison,technique].forEach(el=>el.addEventListener('input',filterRows));filterRows();
const tipq=document.getElementById('tipq'),tips=[...document.querySelectorAll('#tips tbody tr')];
function filterTips(){let n=0;for(const t of tips){const pass=t.dataset.tiptext.includes(tipq.value.toLowerCase());t.style.display=pass?'':'none';if(pass)n++;}document.getElementById('tipcount').textContent=n+' of '+tips.length+' technique atoms shown.'}
tipq.addEventListener('input',filterTips);filterTips();
</script></main></body></html>""")
html_path=Path(__file__).with_name('PowerBI_Visual_UX_Catalog.html')
html_path.write_text(''.join(parts))
print('HTML size',html_path.stat().st_size)
