# Parse built kbdarmac.dll, walk KBDTABLES like Windows does, and compare with map.json.
import struct,sys,json
path,arch,mapf=sys.argv[1:4]
d=open(path,'rb').read()
pe=struct.unpack_from('<I',d,0x3c)[0]; nsec=struct.unpack_from('<H',d,pe+6)[0]; opt=pe+24
magic=struct.unpack_from('<H',d,opt)[0]
base=struct.unpack_from('<Q',d,opt+24)[0] if magic==0x20b else struct.unpack_from('<I',d,opt+28)[0]
sopt=struct.unpack_from('<H',d,pe+20)[0]; secs=[]
for i in range(nsec):
  s=pe+24+sopt+i*40; va,rs,ro=struct.unpack_from('<I4xII',d,s+12-4+4) if False else (struct.unpack_from('<I',d,s+12)[0],struct.unpack_from('<I',d,s+16)[0],struct.unpack_from('<I',d,s+20)[0])
  secs.append((va,rs,ro))
def off(rva):
  for va,rs,ro in secs:
    if va<=rva<va+rs: return ro+rva-va
  raise Exception('rva %x'%rva)
psz=8 if arch in('x64','arm64','wow64') else 4
def ptr(o):
  v=struct.unpack_from('<Q' if psz==8 else '<I',d,o)[0]
  if arch=='wow64': assert v>>32==0
  return 0 if v==0 else off(v-base)
# locate KBDTABLES by signature: fLocaleFlags=0x00010001 then nLgMax,cbLgEntry=0, ... dwType=4
A=lambda x:(x+psz-1)//psz*psz
# field offsets
o=0; F={}
for n in ['mods','wch','dead','kn','kne','knd','vsc']: F[n]=o; o+=psz
F['max']=o; o=A(o+1); F['e0']=o; o+=psz; F['e1']=o; o+=psz; F['flags']=o; o+=4; F['lg']=o; o+=2; o=A(o); F['lig']=o; o+=psz; F['type']=o
hits=[i for i in range(0,len(d)-F['type']-8,4) if struct.unpack_from('<III',d,i+F['type']-(F['type']-F['flags']))[0]==0x10001 and struct.unpack_from('<I',d,i+F['type'])[0]==4]
assert len(hits)==1,hits; t=hits[0]
mods=ptr(t+F['mods']); mx=struct.unpack_from('<H',d,mods+psz)[0]; modnum=list(d[mods+psz+2:mods+psz+2+mx+1])
vkbits=ptr(mods); bits=[]
while d[vkbits]: bits.append((d[vkbits],d[vkbits+1])); vkbits+=2
tab=ptr(t+F['wch']); got={}
while True:
  p=ptr(tab); nm=d[tab+psz]; cb=d[tab+psz+1]
  if not p: break
  while d[p]:
    vk=d[p]; got.setdefault(vk,list(struct.unpack_from('<%dH'%nm,d,p+2)))
    p+=cb
  tab+=A(psz+2)
nvsc=d[t+F['max']]; vsc=ptr(t+F['vsc']); vk_of_sc=[struct.unpack_from('<H',d,vsc+2*i)[0]&0xff for i in range(nvsc)]
exp=json.load(open(mapf)); bad=0
for sc,vn,vk,mk,c in exp:
  assert vk_of_sc[sc]==vk,(sc,vn)
  want=[0xF000 if x is None else ord(x) for x in c]
  if got.get(vk)!=want: bad+=1; print('MISMATCH',vn,got.get(vk),want)
print(arch,'ptr',psz,'mods',bits,modnum,'flags',hex(struct.unpack_from('<I',d,t+F['flags'])[0]),'keys',len(exp),'mismatches',bad,'numpad5',got.get(0x65))
sys.exit(1 if bad else 0)
