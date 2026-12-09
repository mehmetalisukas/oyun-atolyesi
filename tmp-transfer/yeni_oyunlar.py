# Her ünite için yeni tür oyunları üretir: OY listesine ekler
import json,copy,random
TUR={'penalti':('Penaltı Atışı',15),'carkifelek':('Çarkıfelek',15),'goze-al':('Göze Al',14),'puan-tablosu':('Puan Tablosu',25),
 'resim-acma':('Resim Açma',12),
 'ben-kimim':('Ben Kimim?',0),'cevap-panosu':('Cevap Panosu',0),'farkli-olani-bul':('Farklı Olanı Bul',0)}
def yukle():
  U={}
  for f in ['g4','g5','g6','g7','g8','ph6']:
    d={}; exec(open(f'/tmp/at/icerik/{f}.py',encoding='utf-8').read(),d); U.update(d['U'])
  return U
def uret(OY):
  U=yukle()
  sab={}
  for o in OY:
    s=o['veri']['sablon']
    if s in TUR and s not in sab: sab[s]=o['veri']
  assert set(sab)==set(TUR),set(TUR)-set(sab)
  yeni=[]
  for kl,icerik in U.items():
    mil=[o for o in OY if o['klasor']==kl and o['veri']['sablon']=='milyoner'][0]['veri']
    MQ=mil['sorular']; bilgi=mil['bilgi']; unite=bilgi['uniteler'][0].split(': ',1)[1]
    bas=0
    for s,(ad,n) in TUR.items():
      v=copy.deepcopy(sab[s]); b=copy.deepcopy(bilgi); b['oyunAdi']=f'{unite} ({ad})'; b['tarih']='2026-12-08'; v['bilgi']=b
      sure=v['ayar'].get('varsayilanSure',30); gid=f'tahta-{kl}-{s}'
      if n:
        qs=[MQ[(bas+i)%len(MQ)] for i in range(n)]; bas+=n
        v['sorular']=[dict(copy.deepcopy(q),id=f'{gid}-{i}',sure=sure) for i,q in enumerate(qs)]
        if s=='puan-tablosu': v['ayar']['basliklar']=''
      elif s=='ben-kimim':
        r=random.Random(kl+s); L=[]
        for i,(ip,cev,cel) in enumerate(icerik['bk']):
          ops=[cev]+cel; r.shuffle(ops)
          L.append({'q':'\n'.join(ip),'img':None,'opts':[{'t':t,'img':None} for t in ops],'dogru':ops.index(cev),'sure':sure,'id':f'{gid}-{i}'})
        v['sorular']=L
      elif s=='cevap-panosu':
        v['sorular']=[{'q':q,'img':None,'tip':'sirala','sira':c,'opts':[{'t':'','img':None} for _ in range(4)],'dogru':-1,'sure':sure,'id':f'{gid}-{i}'} for i,(q,c) in enumerate(icerik['cp'])]
      elif s=='farkli-olani-bul':
        r=random.Random(kl+s); L=[]
        for i,(fa,ben,ned) in enumerate(icerik['fo']):
          ops=[fa]+ben; r.shuffle(ops)
          L.append({'q':'Hangisi diğerlerinden farklı?\nNeden: '+ned,'img':None,'opts':[{'t':t,'img':None} for t in ops],'dogru':ops.index(fa),'sure':sure,'id':f'{gid}-{i}'})
        v['sorular']=L
      yeni.append({'id':gid,'klasor':kl,'veri':v})
  return yeni
