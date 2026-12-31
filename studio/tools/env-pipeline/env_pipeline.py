#!/usr/bin/env python3
import json,sys,pathlib
TIERS={'hero':2500,'modular':800,'dressing':400,'scatter':200,'tree':1500}
def validate(p):
 d=json.loads(pathlib.Path(p).read_text()); errs=[]; draws=0
 for x in d.get('props',[]):
  if x['tier'] not in TIERS: errs.append(x['id']+' tier')
  elif x['tris']>TIERS[x['tier']]: errs.append(x['id']+' tris')
  if x.get('floating'): errs.append(x['id']+' floating')
  if x.get('blocks_path') or x.get('blocks_door'): errs.append(x['id']+' blocks')
  if not x.get('palette64'): errs.append(x['id']+' palette')
  if x['tier']=='scatter' and x.get('collision'): errs.append(x['id']+' scatter collision')
  draws+= 0 if x.get('instanced') else 1
 if d.get('texel_env_px_m')!=64: errs.append('texel')
 if d.get('layout')!='map-planner': errs.append('layout')
 return {'pass':not errs,'errors':errs,'props':len(d.get('props',[])),'draw_estimate':draws,'qc_lock':85,'poco':'NOT RUN'}
if __name__=='__main__': print(json.dumps(validate(sys.argv[1]),indent=2))
