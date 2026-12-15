"""Import a trusted, previously generated toolbox snapshot. No web, cloud or code execution.
SVG thumbnails are derived from the reviewed snapshot's schematic function only at initial migration;
subsequent imports preserve existing thumbnails and regenerate metadata, not Python from the archive.
"""
from pathlib import Path
import sys, json, zipfile, re, hashlib, shutil
ROOT = Path(__file__).resolve().parents[1]
if len(sys.argv)!=2: raise SystemExit('Usage: python scripts/import_toolbox.py <trusted toolbox.zip>')
z=zipfile.ZipFile(sys.argv[1]); names=z.namelist(); assert len(names)==len(set(names)), 'duplicate archive members'
assert all(re.fullmatch(r'[A-Za-z0-9_.-]+', n) and n not in ('.','..') for n in names), 'unexpected archive path'
assert sum(i.file_size for i in z.infolist())<80*1024*1024, 'archive too large for starter'
catalog=json.loads(z.read('PowerBI_Visual_UX_Catalog.json'))
for k in ('patterns','technique_atoms'):
 ids=[r['id'] for r in catalog[k]]; assert len(ids)==len(set(ids)), f'duplicate {k} ID'
assert all(re.fullmatch(r'PBI-UX-\d+',p['id']) for p in catalog['patterns'])
public=ROOT/'public'; lib=public/'library'; labs=public/'labs'; data=public/'data'
for folder in (lib,labs):
 shutil.rmtree(folder,ignore_errors=True); folder.mkdir(parents=True)
data.mkdir(exist_ok=True)
metadata={r['path']:r for r in catalog.get('prototype_assets',[])}
assets=[]
for name in sorted(names):
 raw=z.read(name); (lib/name).write_bytes(raw)
 meta=metadata.get(name,{})
 # Render only isolated comparison prototypes, not source files or the entire old catalog.
 demo=name.endswith('.html') and name!='PowerBI_Visual_UX_Catalog.html'
 if demo:
  content=raw.decode('utf-8'); policy='<meta http-equiv="Content-Security-Policy" content="default-src \'none\'; script-src \'unsafe-inline\'; style-src \'unsafe-inline\'; img-src data: blob:; font-src data:; connect-src \'none\'; form-action \'none\'; base-uri \'none\'">'
  content,count=re.subn(r'(<head\b[^>]*>)',lambda m:m.group(1)+policy,content,count=1,flags=re.I)
  if count: (labs/name).write_text(content,encoding='utf-8')
  else: demo=False
 assets.append({'path':name,'kind':name.rsplit('.',1)[-1].upper(),'size':len(raw),'sha256':hashlib.sha256(raw).hexdigest(),'use':meta.get('use','Original archive file; review before reuse.'),'status':meta.get('status','Preserved source snapshot; not newly validated.'),'lab':demo})
# Hand-reviewed pattern-to-batch mapping. Related files are research-batch references, not guaranteed direct implementations.
links=json.loads((ROOT/'docs'/'pattern-assets.json').read_text())
asset_set=set(names); clean={}
for key,refs in links.items():
 if key not in {p['id'] for p in catalog['patterns']}:continue
 clean[key]=[n for n in refs if n in asset_set]
missing=sorted(set(metadata)-asset_set)
tech_missing=sorted({r for t in catalog['technique_atoms'] for r in t['reusable_with'] if r not in {p['id'] for p in catalog['patterns']}})
registry={'catalog':catalog,'assets':assets,'patternAssets':clean,'missingAssetReferences':missing,'unresolvedTechniqueLinks':tech_missing,'snapshotSha256':hashlib.sha256(Path(sys.argv[1]).read_bytes()).hexdigest()}
(data/'registry.json').write_text(json.dumps(registry,ensure_ascii=False),encoding='utf-8')
print(f"Imported {len(catalog['patterns'])} patterns, {len(catalog['technique_atoms'])} techniques, {len(catalog['influencers'])} creators, {len(assets)} original files; {len(missing)} missing legacy asset references; {len(tech_missing)} unresolved technique links.")
