import math, itertools
import FreeCAD as App, Part
V=App.Vector
X,Y,Z=V(1,0,0),V(0,1,0),V(0,0,1)
def box(x,y,z,a,b,c):
    return Part.makeBox(a,b,c,V(x,y,z))
def cyl(r,h,p,axis=Z):
    return Part.makeCylinder(r,h,V(*p),axis)
def aim(d,pan,tilt):
    d.Gimbal.Pan=pan
    d.Gimbal.Tilt=tilt
    d.recompute()
    assert abs(d.Gimbal.Pan-pan)<.00001 and abs(d.Gimbal.Tilt-tilt)<.00001
    direction=d.CamHood.Placement.Rotation.multVec(X)
    assert abs(direction.z+math.sin(math.radians(tilt)))<1.e-6
    assert abs(math.degrees(math.atan2(direction.y,direction.x))-pan)<1.e-6

def verify(d):
    head=list(d.Head02.Group)
    fixed=[o for o in d.Objects if o.TypeId=='Part::Feature' and o not in head]
    assert all(o.Shape.isValid() and 'Invalid' not in o.State for o in head+fixed)
    assert all(len(o.Shape.Solids)==1 for o in (d.CamHood,d.PanHead))
    stats={'angles_checked':[],'pairs_tested':0,'booleans':0,'overlaps':[]}
    def check(a,b):
        stats['pairs_tested']+=1
        if not a.Shape.BoundBox.intersect(b.Shape.BoundBox):return
        stats['booleans']+=1
        vol=a.Shape.common(b.Shape).Volume
        if abs(vol)>1.e-5:stats['overlaps'].append([d.Gimbal.Pan,d.Gimbal.Tilt,a.Name,b.Name,round(vol,6)])
    moving=[o for o in head if 'Gimbal.Tilt' in o.ExpressionEngine[0][1]]
    stationary=[o for o in head if o not in moving]
    assert d.CamHood in moving and d.PanHead in stationary
    def run(p,t,full=False):
        aim(d,p,t)
        stats['angles_checked'].append((p,t))
        for a,b in (itertools.combinations(head,2) if full else itertools.product(moving,stationary)):check(a,b)
        for a,b in itertools.product(head,fixed):check(a,b)
    # Pan is rigid rotation about the fixed mast. Check stops and intermediate positions.
    try:
        run(0,20,True)
        for t in range(-15,36,5):
            if t!=20:run(0,t)
        for p in (-80,-40,40,80):
            for t in (-15,35):run(p,t)
        aim(d,0,0)
        # clearance for a 25 x 24 board sliding in from the rear
        guide=box(46,-12.5,267,22.17,25,24)
        for o in (d.CamHood,d.REF_TiltFix,d.REF_Pivot):
            assert guide.common(o.Shape).Volume<.0001,o.Name
        # through access to both horn screws with camera board removed
        for z in (-9,9):
            tool=cyl(1.6,47,(64,-12.87,279+z),Y)
            for o in (d.CamHood,d.PanHead,d.REF_Pivot):
                assert tool.common(o.Shape).Volume<.0001,o.Name
        stats['board_insertion_and_driver_clearance']=True
    finally:
        aim(d,0,20)
    assert not stats['overlaps'],stats['overlaps']
    return stats
