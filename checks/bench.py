from pathlib import Path
import runpy,sys,json,types
base=Path(__file__).resolve().parents[1]/'firmware'
for p in base.rglob('*.py'):
    compile(p.read_text(),p.name,'exec')
api=runpy.run_path(str(base/'pi/rover.py'))
drive=api['drive']
for pair,expected in [([800,900],(18,18)),([200,820],(0,0)),([420,420],(0,0)),([500,800],(16,5)),([900,500],(5,16))]:
    assert drive(dict(seq=4,mm=pair),3)==expected
for seq,pair in [(4,[600,600]),(5,[None,540]),(5,[0,500]),(5,[4800,600])]:
    try:drive(dict(seq=seq,mm=pair),4)
    except ValueError:pass
    else:raise AssertionError
class Wire:
    def __init__(self,*args,**kw):self.in_waiting=0
    def __enter__(self):return self
    def __exit__(self,*args):pass
    def reset_input_buffer(self):pass
    def readline(self):pass
    def read_until(self,*args):return next(packets)
class Motor:
    def __init__(self,a,b,mode):
        assert mode==2 and b==a+1
        self.id=a
        log[a]=[]
    def speed(self,n):log[self.id].append(n)
sys.modules['serial']=types.SimpleNamespace(Serial=Wire)
sys.modules['robot_hat']=types.SimpleNamespace(Motor=Motor,PWM=int)
sys.argv=['rover','fake','--arm']
for end,error in [(b'',TimeoutError),(b'bad\n',ValueError),(b'{"seq":5,"mm":[500,500]}\n',ValueError),(b'{"seq":4,"mm":[90,400]}\n',None)]:
    log={}
    packets=iter([(json.dumps(dict(seq=i,mm=[710,800]))+'\n').encode() for i in [1,2,3]]+[end])
    try:api['main']()
    except Exception as e:assert error is not None and isinstance(e,error),e
    else:assert error is None
    assert log=={12:[18,0],14:[18,0],16:[-18,0],18:[-18,0]}
print('syntax ok, 9 drive decisions and 4 mocked shutdown paths passed')
