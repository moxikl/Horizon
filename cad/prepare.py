"""v0.2 engineering draft. AI-assisted. Run build on a fresh copy of the tagged v0.2."""
import FreeCAD as App, Part, math, itertools
V=App.Vector
X,Y,Z=V(1,0,0),V(0,1,0),V(0,0,1)
def block(x,y,z,a,b,c):
    return Part.makeBox(a,b,c,V(x,y,z))
def pin(x,y,z,d,h,axis=Z):
    return Part.makeCylinder(d/2,h,V(x,y,z),axis)
def rounded(b,r):
    return b.makeFillet(r,[e for e in b.Edges if e.BoundBox.ZLength>0.01])
def clean(s):
    s=s.removeSplitter()
    assert s.isValid() and len(s.Solids)==1
    return s.Solids[0]
def local(o):
    s=o.Shape.copy()
    s.Placement=App.Placement()
    return s
pi=list(itertools.product([11.5,69.5],[-24.5,24.5]))
gps=list(itertools.product([-22.5,7.5],[33.5,53.5]))
carrier=list(itertools.product([56.03,83.97],[32.86,50.64]))
tof=[(y+dy,z) for y in (-33,33) for dy,z in ((-10.16,113.65),(10.16,126.35))]
pan=[44.55,72.25]
def build(d):
    def put(name,label,s,color=(.21,.47,.35)):
        o=d.addObject("Part::Feature",name)
        o.Label=label
        o.Shape=s
        if App.GuiUp:o.ViewObject.ShapeColor=color
        return o
    for name in ('REF_LTE','LTEClip_A','LTEClip_B','REF_INA226','REF_Fuse','REF_ChargePort','REF_Switch'):
        d.removeObject(name)
    body=d.Chassis.Shape
    # clear obsolete electronics posts and false pockets
    for x,y in itertools.product([-19,2],[-51,-37]):
        body=body.cut(pin(x,y,85,5.4,6))
    for x,y in itertools.product([58,75],[35.5,48]):
        body=body.cut(pin(x,y,85,5.4,6))
    for x in (-17.46,2.86):
        body=body.cut(pin(x,9.45,85,7.2,7))
    for x,y in pi:
        body=body.cut(pin(x,y,85,2.1,11))
    for y in (-33,33):
        for dy in (-10.15,10.15):
            body=body.cut(pin(115,y+dy,120,6.1,7,X))
            body=body.fuse(pin(121.99,y+dy,120,2.14,1.05,X))
    # diagonal M2.5 seats, matched to ADA3967 board. keep the optical aperture clear
    for y,z in tof:
        body=body.fuse(pin(116,y,z,5.6,6.5,X)).cut(pin(115,y,z,2.1,8,X))
    for o,y in zip((d.REF_VL53_0,d.REF_VL53_1),(-33,33)):
        s=block(114.4,y-12.7,111.11,1.6,25.4,17.78).fuse(block(116,y-2.3,117.8,1.2,4.6,4.4))
        for dy,z in itertools.product([-10.16,10.16],[113.65,126.35]):
            s=s.cut(pin(114,y+dy,z,2.8,3,X))
        o.Shape=clean(s)
        o.Label='adafruit 3967 '+('left' if y>0 else 'right')
    # 2.54 mm grid. mount the xiao on a carrier, not through its pads
    board=block(53.49,30.32,91,33.02,22.86,1.6)
    for x,y in carrier:
        body=body.fuse(pin(x,y,85,5.6,6)).cut(pin(x,y,85,2.1,7))
        board=board.cut(pin(x,y,90,2.8,4))
    put('REF_Carrier','xiao carrier',clean(board),(.67,.46,.25))
    d.REF_XIAO.Placement=App.Placement(V(3.5,0,4.6),App.Rotation())
    # adhesive shelf for the imu. avoid relying on clone hole spacing
    body=body.fuse(rounded(block(-20,0,85,24,19,6),2))
    put('REF_Pad','imu tape',block(-17,2,91,18,15,2),(.27,.29,.34))
    d.REF_IMU.Shape=block(-18.3,1.45,93,22,16,4.6)
    d.REF_IMU.Label='gy-521 envelope'
    s=block(-25.5,30.5,89,36,26,1.6).fuse(block(-19.5,34,90.6,24,19,3.4))
    for x,y in gps:s=s.cut(pin(x,y,88,3,4))
    d.REF_GPS_Mod.Shape=clean(s)
    d.REF_GPS_Mod.Label='neo-6m | check 30 x 20 pitch'
    d.REF_GPS_Ant.Shape=block(-22.5,27.5,173,25,25,9)
    # strap threads under the tray and around the pack
    for x in (-88,-56):body=body.fuse(block(x-2,-22,85,4,44,2))
    for y in (-24.5,24.5):
        body=body.cut(rounded(block(-83,y-1.6,79,22,3.2,10),1.2))
    d.REF_BatteryPack.Label='2s sunfounder | maximum envelope'
    d.REF_BatteryPack.Placement=App.Placement(V(-1,0,-.5),App.Rotation())
    d.Chassis.Shape=clean(body)
    # bores through board references and the 28 mm spacer stack
    for o in (d.REF_Pi5,d.REF_HAT,d.REF_Spacers):
        s=o.Shape
        for x,y in pi:s=s.cut(pin(x,y,94,2.8 if o!=d.REF_Spacers else 2.1,35))
        o.Shape=s.removeSplitter()
    d.REF_Pi5.Label='pi 5 + cooler clearance'
    # service opening over the switch and charge inlet. clear the two stale antenna holes
    lid=d.TopCover.Shape
    for y in (-40,40):lid=lid.fuse(pin(-108,y,168,6.4,5))
    for x,y in itertools.product([-98,-38],[-27.5,27.5]):lid=lid.fuse(pin(x,y,168,2.5,.5))
    lid=lid.cut(rounded(block(5,-40,167,35,22,8),3))
    # allow for a 5.7 mm button head plus print tolerance
    for x,y in itertools.product([-95,-45,45,95],[-51.5,51.5]):
        lid=lid.cut(pin(x,y,170.2,6.5,4))
    d.TopCover.Shape=clean(lid)
    # identical pan and tilt reference servos, shaft at x=64
    motor=local(d.REF_ServoTilt)
    motor.rotate(V(),X,90)
    motor.translate(V(64,0,263))
    d.REF_ServoPan.Shape=motor
    d.REF_ServoPan.Label='pan mg90s | check spline and ears'
    mast=d.MastBase.Shape.cut(block(30,-30,209,70,60,30))
    top=rounded(block(39,-13,209,39,26,23),3)
    top=top.cut(rounded(block(46.65,-6.5,211.5,23.5,13,22),.9))
    # horizontal exit below the fixing screw, vertical duct for threaded leads
    top=top.cut(block(68,-3,211,12,6,6))
    top=top.cut(pin(64,0,208,12,5))
    for x in pan:top=top.cut(pin(x,0,225,1.7,9))
    d.MastBase.Shape=clean(mast.fuse(top))
    def screw(x,y):
        return pin(x,y,228.5,1.64,6).fuse(pin(x,y,234.5,3.8,2))
    put('REF_PanFix','pan ear screws',Part.makeCompound([screw(x,0) for x in pan]),(.68,.72,.76))
    # match the countersunk m2 x 4 and 0.5 mm pivot washer
    hood=local(d.CamHood)
    hardware=[local(d.REF_TiltFix).Solids[-1]]
    for z in (-9,9):
        hood=hood.cut(Part.makeCone(2.35,1.15,1.2,V(0,-13.85,z),-Y))
        hardware.append(Part.makeCone(2.05,.82,1.23,V(0,-13.9,z),-Y).fuse(pin(0,-15.13,z,1.64,2.77,-Y)))
    d.CamHood.Shape=clean(hood)
    d.REF_TiltFix.Shape=Part.makeCompound(hardware)
    d.REF_Washer.Shape=pin(0,23.5,0,7,.5,Y).cut(pin(0,23.4,0,3.3,.8,Y))
    pivot=local(d.REF_Pivot)
    pivot.translate(V(0,-.3,0))
    d.REF_Pivot.Shape=Part.makeCompound([pivot])
    for o in (d.CamHood,d.REF_TiltFix,d.REF_Washer,d.REF_Pivot):o.touch()
    # aslong jgb37-520 30:1, gearbox face 64, pilot 6 and exposed shaft 15.5.
    # clock the offset down, keep the clamp reference frame.
    motors=[]
    for loc,i,j in [('FL',1,1),('FR',1,-1),('RL',-1,1),('RR',-1,-1)]:
        x=i*112
        assembly=pin(x,42*j,55,37,22,Y*j)
        assembly=assembly.fuse(pin(x,19.3*j,55,33,22.7,Y*j))
        assembly=assembly.fuse(pin(x,64*j,48,13,6,Y*j))
        shaft=pin(x,70*j,48,6,15.5,Y*j)
        flat=block(x+(2.55 if j>0 else -6.55),73.5 if j>0 else -86,44,4,12.5,8)
        motors.append(clean(assembly.fuse(shaft.cut(flat))))
        for prefix in ('Hub_','Tire_'):
            part=d.getObject(prefix+loc)
            placement=part.Placement
            if prefix=='Hub_':
                part.Shape=clean(local(part).cut(pin(0,-23,0,6.4,2.2,Y)))
            part.Placement=App.Placement(V(0,0,-7),App.Rotation()).multiply(placement)
    for o in (d.REF_HubNuts,d.REF_HubScrews):
        o.Placement=App.Placement(V(0,0,-7),App.Rotation())
    d.REF_Motors.Shape=Part.makeCompound(motors)
    d.REF_Motors.Label='jgb37-520 | 30:1 | shaft 7 mm below centre'
    # head clearance envelopes and minor diameters for thread engagement
    metal=(.67,.70,.74)
    def bolt(p,axis,length,free,minor,major,head,h):
        return Part.makeCylinder(major/2,free,p,axis).fuse(Part.makeCylinder(minor/2,length,p,axis)).fuse(Part.makeCylinder(head/2,h,p,-axis))
    def insert(x,y,z):
        return pin(x,y,z,4.28,4.8).cut(pin(x,y,z-.1,2.52,5))
    inserts=[]
    fix=[]
    for x,y in itertools.product([-95,-45,45,95],[-51.5,51.5]):
        inserts.append(insert(x,y,163.2))
        fix.append(bolt(V(x,y,170.2),-Z,8,2.2,2.46,3,5.7,1.65))
    for x,y in itertools.product([50,78],[-14,14]):
        inserts.append(insert(x,y,173))
        fix.append(bolt(V(x,y,168),Z,10,5,2.46,3,5.5,3))
    put('REF_Inserts','12 m3 inserts',Part.makeCompound(inserts),(.78,.62,.28))
    put('REF_LidBolts','cover and mast screws',Part.makeCompound(fix),metal)
    fix=[]
    for y,z in tof:fix.append(bolt(V(114.4,y,z),X,4,1.6,2.04,2.5,4.5,2.5))
    for group,z in [(carrier,92.6),(gps,90.6),(pi,126.2)]:
        for x,y in group:
            fix.append(bolt(V(x,y,z),-Z,6 if group==pi else 4,1.6,2.04,2.5,4.5,2.5))
    put('REF_ElectronicsFix','m2.5 board screws',Part.makeCompound(fix),metal)
    d.recompute()
    return d
