import FreeCAD
from pathlib import Path
import runpy, json, csv, itertools, math
import FreeCAD as App, Part, Import, MeshPart, Mesh
V=App.Vector
root=Path(__file__).resolve().parents[1]
import tempfile,shutil
out=Path(tempfile.mkdtemp(prefix='horizon-audit-'))
audit=out/'checks'
for sub in ['cad','stl','checks']:(out/sub).mkdir()
for file in ['prepare.py','horizon-v0.2.FCStd']:shutil.copy(root/'cad'/file,out/'cad'/file)
doc=App.openDocument(str(out/'cad/horizon-v0.2.FCStd'))
doc.recompute()
parts=[o for o in doc.Objects if o.TypeId=='Part::Feature']
p=runpy.run_path(str(out/'cad/prepare.py'))
check=runpy.run_path(str(root/'checks/head.py'))
results={'version':App.Version()[:3],'parts':len(parts),'solids':sum(len(o.Shape.Solids) for o in parts)}
def save():
 (audit/'checks.json').write_text(json.dumps(results,indent=2))
results['invalid']=[o.Name for o in parts if not o.Shape.isValid() or 'Invalid' in o.State]
results['overlap_mm3']=[]
results['pairs']=0
for a,b in itertools.combinations(parts,2):
 results['pairs']+=1
 if not a.Shape.BoundBox.intersect(b.Shape.BoundBox):continue
 v=a.Shape.common(b.Shape).Volume
 if abs(v)>1e-5:results['overlap_mm3'].append([a.Name,b.Name,v])
save()
names={'Chassis':('chassis',1),'TopCover':('cover',1),'MastBase':('mast',1),'CamHood':('camera_hood',1),'PanHead':('pan_head',1),'Hub_FL':('wheel_hub',4),'Tire_FL':('wheel_tire',4),'MotorClamp_FL':('motor_clamp_A',2),'MotorClamp_FR':('motor_clamp_B',2)}
results['meshes']={}
with open(out/'stl/quantities.csv','w') as f:
 w=csv.writer(f)
 w.writerow(['file','qty','material','x_mm','y_mm','z_mm'])
 for name,(stem,count) in names.items():
  sh=p['local'](doc.getObject(name))
  if name.startswith(('Hub','Tire','MotorClamp')):sh.rotate(V(),V(1,0,0),90)
  sh.translate(V(0,0,-sh.BoundBox.ZMin))
  mesh=MeshPart.meshFromShape(Shape=sh,LinearDeflection=.045,AngularDeflection=.10,Relative=False)
  mesh.harmonizeNormals()
  if mesh.Volume<0:mesh.flipNormals()
  path=out/'stl'/(stem+'.stl')
  mesh.write(str(path))
  m=Mesh.Mesh(str(path))
  b=m.BoundBox
  w.writerow([path.name,count,'tpu 95a' if name=='Tire_FL' else 'petg',*[round(t,2) for t in (b.XLength,b.YLength,b.ZLength)]])
  results['meshes'][stem]=[m.isSolid(),m.countComponents(),m.hasSelfIntersections(),round(m.Volume/sh.Volume,6)]
save()
step=out/'cad/horizon-v0.2.step'
Import.export(parts,str(step))
back=Part.read(str(step))
results['step']={'valid':back.isValid(),'solids':len(back.Solids),'volume_ratio':back.Volume/sum(o.Shape.Volume for o in parts)}
save()
h=[]
def bore(name,label,pos,axis,d,length):
 cyl=Part.makeCylinder(d/2-.025,length,V(*pos),V(*axis))
 v=cyl.common(doc.getObject(name).Shape).Volume
 h.append([name,label,*pos,*axis,d,length,round(v,5)])
up=(0,0,1)
for x,y in p['pi']+p['gps']+p['carrier']:bore('Chassis','board',(x,y,85.01),up,2.1,13)
for y,z in p['tof']:bore('Chassis','tof',(115,y,z),(1,0,0),2.1,7.99)
for x in p['pan']:bore('MastBase','pan',(x,0,225.01),up,1.7,9)
for x,y in itertools.product([-95,-45,45,95],[-51.5,51.5]):
 bore('TopCover','lid',(x,y,167),up,3.4,8)
 bore('Chassis','insert',(x,y,161.01),up,4.3,9)
for x,y in itertools.product([50,78],[-14,14]):
 bore('TopCover','mast',(x,y,167),up,3.4,8)
 bore('MastBase','insert',(x,y,172),up,4.3,7.99)
for i,j in itertools.product([-1,1],repeat=2):
 for x in [104.5,111.8]:bore('Chassis','clamp',(x*i,52*j,79),up,3.4,7)
with open(audit/'holes.csv','w') as f:
 w=csv.writer(f)
 w.writerow('part,type,x,y,z,dx,dy,dz,diameter_mm,probe_length_mm,obstruction_mm3'.split(','))
 w.writerows(h)
results['probes']=len(h)
results['blocked']=[r for r in h if r[-1]]
results['strap_obstructions']=[p['block'](-82,y-1.25,79,20,2.5,9).common(doc.Chassis.Shape).Volume for y in [-24.5,24.5]]
results['drive']={}
for loc in ('FL','FR','RL','RR'):
 hub=doc.getObject('Hub_'+loc).Shape
 tyre=doc.getObject('Tire_'+loc).Shape
 clamp=doc.getObject('MotorClamp_'+loc).Shape
 results['drive'][loc]={'tyre_body':tyre.distToShape(doc.Chassis.Shape)[0],'clamp_motor':clamp.distToShape(doc.REF_Motors.Shape)[0],'clamp_ground':clamp.BoundBox.ZMin-tyre.BoundBox.ZMin,'shaft_hub':hub.distToShape(doc.REF_Motors.Shape)[0]}
save()
results['camera']=check['verify'](doc)
save()
assert not results['invalid'] and not results['overlap_mm3'] and not results['blocked']
assert all(a and n==1 and not i and abs(v-1)<.002 for a,n,i,v in results['meshes'].values())
assert results['solids']==len(back.Solids) and back.isValid() and abs(results['step']['volume_ratio']-1)<1e-5
access=[]
for name in ['REF_PanFix','REF_ElectronicsFix','REF_LidBolts','REF_FloorScrews','REF_PinchBolts']:
 for so in doc.getObject(name).Shape.Solids:
  b=so.BoundBox
  x,y,z=b.Center
  ax=V(0,0,1)
  pos=V(x,y,b.ZMax)
  skip=set()
  if name=='REF_PinchBolts':ax=-ax;pos.z=b.ZMin
  if name=='REF_LidBolts' and b.ZMin>164:
   ax=-ax;pos.z=b.ZMin
   skip={o.Name for o in parts if o.Name not in ('TopCover','MastBase','REF_Inserts','REF_LidBolts')}
  if name=='REF_ElectronicsFix':
   skip={'TopCover','MastBase','REF_LidBolts','REF_GPS_Ant'}
   if x>110:
    ax=V(-1,0,0);pos=V(b.XMin,y,z)
    skip.update(['REF_Pi5','REF_Spacers','REF_HAT'])
  if name=='REF_PanFix':skip={o.Name for o in doc.Head02.Group}
  tool=Part.makeCylinder(1.7,70,pos,ax)
  hit=[o.Name for o in parts if o.Name!=name and o.Name not in skip and o.Shape.BoundBox.intersect(tool.BoundBox) and o.Shape.common(tool).Volume>1e-4]
  access.append([name,*[round(q,2) for q in pos],hit])
print(len(access),[a for a in access if a[-1]])
(audit/'access.json').write_text(json.dumps(access,indent=2))

import runpy
rev=check
head=list(doc.Head02.Group)
fixed=[o for o in parts if o not in head]
hits=[]
poses=0
for pan in range(-80,81,10):
 for tilt in range(-15,36,5):
  rev['aim'](doc,pan,tilt)
  poses+=1
  for a,b in itertools.product(head,fixed):
   if a.Shape.BoundBox.intersect(b.Shape.BoundBox) and a.Shape.common(b.Shape).Volume>1e-5:hits.append([pan,tilt,a.Name,b.Name])
print(poses,hits)
result=dict(poses=poses,pan_deg=list(range(-80,81,10)),tilt_deg=list(range(-15,36,5)),head_vs_fixed_overlaps=hits)
(audit/'sweep.json').write_text(json.dumps(result,indent=2))

assert not hits and not any(a[-1] for a in access) and not any(results['strap_obstructions'])
print('ok',out)
