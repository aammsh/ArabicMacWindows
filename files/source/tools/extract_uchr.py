import struct,sys,json
d=open(sys.argv[1],'rb').read(); want=int(sys.argv[2])
n=struct.unpack_from('<I',d,4)[0]
for k in range(n):
  f=struct.unpack_from('<16i',d,0x20+k*0x40)
  if f[2]==want: break
u=d[f[7]:f[7]+f[6]]
fmt,ver,feat,cnt=struct.unpack_from('<HHII',u,0)
first,last,m2t,k2c,sr,st,sq=struct.unpack_from('<7I',u,12)
mf,deft,mc=struct.unpack_from('<HHI',u,m2t); mods=list(u[m2t+8:m2t+8+mc])
kf,tsize,tc=struct.unpack_from('<HHI',u,k2c); toffs=struct.unpack_from('<%dI'%tc,u,k2c+8)
tables=[struct.unpack_from('<%dH'%tsize,u,o) for o in toffs]
seqs=[]
if sq:
  sf,sc=struct.unpack_from('<HH',u,sq); so=struct.unpack_from('<%dH'%(sc+1),u,sq+4)
  seqs=[u[sq+so[i]:sq+so[i+1]].decode('utf-16le') for i in range(sc)]
states=None
if sr:
  rf,rc=struct.unpack_from('<HH',u,sr); states=rc
print('mods',mods,'default',deft,'tables',tc,'size',tsize,'seqs',seqs,'states',states,file=sys.stderr)
names={0:'A',1:'S',2:'D',3:'F',4:'H',5:'G',6:'Z',7:'X',8:'C',9:'V',10:'ISO',11:'B',12:'Q',13:'W',14:'E',15:'R',16:'Y',17:'T',18:'1',19:'2',20:'3',21:'4',22:'6',23:'5',24:'=',25:'9',26:'7',27:'-',28:'8',29:'0',30:']',31:'O',32:'U',33:'[',34:'I',35:'P',37:'L',38:'J',39:"'",40:'K',41:';',42:'\\',43:',',44:'/',45:'N',46:'M',47:'.',50:'`',49:'SPACE'}
def val(v):
  if v in (0xFFFE,0xFFFF): return None
  if v&0xC000==0x4000: return seqs[v&0x3fff]
  if v&0xC000==0x8000: return 'STATE%d'%(v&0x3fff)
  return chr(v)
# layer tables: none=0, shift=2, caps=4, opt=8, opt+shift=10
layer={L:mods[i] if i<len(mods) else deft for L,i in [('base',0),('shift',2),('caps',4),('opt',8),('optshift',10)]}
print('layers',layer,file=sys.stderr)
out={}
for kc,nm in names.items():
  out[nm]={L:val(tables[t][kc]) for L,t in layer.items()}
json.dump(out,sys.stdout,ensure_ascii=False,indent=0)
