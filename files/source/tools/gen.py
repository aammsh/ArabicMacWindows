import json,sys,os
src=json.load(open(sys.argv[1])); out=sys.argv[2]
NONE=None
# (scancode, VK name, VK code, mac key)
keys=[(0x29,'OEM_3',0xC0,'`'),
 *[(0x02+i,str((i+1)%10),ord(str((i+1)%10)),str((i+1)%10)) for i in range(10)],
 (0x0c,'OEM_MINUS',0xBD,'-'),(0x0d,'OEM_PLUS',0xBB,'='),
 *[(sc,c,ord(c),c) for sc,c in zip(range(0x10,0x1a),'QWERTYUIOP')],
 (0x1a,'OEM_4',0xDB,'['),(0x1b,'OEM_6',0xDD,']'),(0x2b,'OEM_5',0xDC,'\\'),
 *[(sc,c,ord(c),c) for sc,c in zip(range(0x1e,0x27),'ASDFGHJKL')],
 (0x27,'OEM_1',0xBA,';'),(0x28,'OEM_7',0xDE,"'"),
 *[(sc,c,ord(c),c) for sc,c in zip(range(0x2c,0x33),'ZXCVBNM')],
 (0x33,'OEM_COMMA',0xBC,','),(0x34,'OEM_PERIOD',0xBE,'.'),(0x35,'OEM_2',0xBF,'/'),
 (0x56,'OEM_102',0xE2,'\\'),(0x39,'SPACE',0x20,'SPACE')]
ctrl={'[':0x1b,']':0x1d,'\\':0x1c,'SPACE':0x20}
shctrl={'2':0x00,'6':0x1e,'-':0x1f}
rows=[]
for sc,vn,vk,mk in keys:
  m=src[mk]
  base=m['caps'] if mk.isdigit() else m['base']   # user chose Western digits always
  c=[base,m['shift'],NONE,NONE,m['opt'],m['optshift']]
  if len(mk)==1 and mk.isalpha(): c[2]=chr(ord(mk)-64)
  if mk in ctrl: c[2]=chr(ctrl[mk])
  if mk in shctrl: c[3]=chr(shctrl[mk])
  rows.append((sc,vn,vk,mk,c))
json.dump([(sc,vn,vk,mk,c) for sc,vn,vk,mk,c in rows],open(os.path.join(out,'map.json'),'w'),ensure_ascii=False,indent=0)
# ---------- KLC ----------
def k(ch): return '-1' if ch is None else '%04x'%ord(ch)
L=[]
L.append('KBD\tkbdarmac\t"Arabic (Mac)"\r\n\r\nCOPYRIGHT\t"(c) 2026 Abdullah"\r\n\r\nCOMPANY\t"Abdullah"\r\n\r\nLOCALENAME\t"ar-SA"\r\n\r\nLOCALEID\t"00000401"\r\n\r\nVERSION\t1.0\r\n\r\n')
L.append('SHIFTSTATE\r\n\r\n0\t//Column 4\r\n1\t//Column 5 : Shft\r\n2\t//Column 6 :       Ctrl\r\n3\t//Column 7 : Shft  Ctrl\r\n6\t//Column 8 :       Ctrl Alt\r\n7\t//Column 9 : Shft  Ctrl Alt\r\n\r\n')
L.append('LAYOUT\t\t;an extra \'@\' at the end is a dead key\r\n\r\n//SC\tVK_\t\tCap\t0\t1\t2\t3\t6\t7\r\n')
for sc,vn,vk,mk,c in rows:
  L.append('%02x\t%s\t\t0\t%s\r\n'%(sc,vn,'\t'.join(k(x) for x in c)))
L.append('53\tDECIMAL\t\t0\t002e\t002e\t-1\t-1\t-1\t-1\r\n\r\n')
L.append('KEYNAME\r\n\r\n01\tEsc\r\n0e\tBackspace\r\n0f\tTab\r\n1c\tEnter\r\n1d\tCtrl\r\n2a\tShift\r\n36\t"Right Shift"\r\n37\t"Num *"\r\n38\tAlt\r\n39\tSpace\r\n3a\t"Caps Lock"\r\n3b\tF1\r\n3c\tF2\r\n3d\tF3\r\n3e\tF4\r\n3f\tF5\r\n40\tF6\r\n41\tF7\r\n42\tF8\r\n43\tF9\r\n44\tF10\r\n45\tPause\r\n46\t"Scroll Lock"\r\n47\t"Num 7"\r\n48\t"Num 8"\r\n49\t"Num 9"\r\n4a\t"Num -"\r\n4b\t"Num 4"\r\n4c\t"Num 5"\r\n4d\t"Num 6"\r\n4e\t"Num +"\r\n4f\t"Num 1"\r\n50\t"Num 2"\r\n51\t"Num 3"\r\n52\t"Num 0"\r\n53\t"Num Del"\r\n54\t"Sys Req"\r\n57\tF11\r\n58\tF12\r\n\r\n')
L.append('KEYNAME_EXT\r\n\r\n1c\t"Num Enter"\r\n1d\t"Right Ctrl"\r\n35\t"Num /"\r\n37\t"Prnt Scrn"\r\n38\t"Right Alt"\r\n45\t"Num Lock"\r\n46\tBreak\r\n47\tHome\r\n48\tUp\r\n49\t"Page Up"\r\n4b\tLeft\r\n4d\tRight\r\n4f\tEnd\r\n50\tDown\r\n51\t"Page Down"\r\n52\tInsert\r\n53\tDelete\r\n54\t<00>\r\n56\tHelp\r\n5b\t"Left Windows"\r\n5c\t"Right Windows"\r\n5d\tApplication\r\n\r\n')
L.append('DESCRIPTIONS\r\n\r\n0409\tArabic (Mac)\r\n\r\nLANGUAGENAMES\r\n\r\n0409\tArabic (Saudi Arabia)\r\n\r\nENDKBD\r\n')
open(os.path.join(out,'ArabicMac.klc'),'wb').write('﻿'.encode('utf-16-le')+''.join(L).encode('utf-16-le'))
# ---------- C source ----------
def w(ch): return 'WCH_NONE' if ch is None else '0x%04x'%ord(ch)
main=[]
for sc,vn,vk,mk,c in rows:
  if vn=='SPACE': continue
  main.append('  {0x%02x, 0, {%s}},  /* %s */'%(vk,', '.join(w(x) for x in c),vn))
sp=[r for r in rows if r[1]=='SPACE'][0][4]
main.append('  {VK_SPACE, 0, {%s}},'%', '.join(w(x) for x in sp))
open(os.path.join(out,'keys.inc'),'w').write('\n'.join(main)+'\n')
