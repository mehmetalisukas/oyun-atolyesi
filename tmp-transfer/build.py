import sys,re,json,base64,time
sys.path.insert(0,'/tmp/at')
from xor import ac,kapa
SEC=['kacis-odasi','goze-al','puan-tablosu','cevap-panosu','tahta-yarisma','milyoner','penalti','carkifelek','resim-acma','farkli-olani-bul','ben-kimim','dogru-yanlis','eslestir','hafiza-kartlari','kelime-avi','eksik-kelime','bulmaca','adam-asmaca','cumle-kur']
if False: SEC=['yarisma','milyoner','cevabi-yaz','kelime-avi','hafiza-kartlari','eslestir','dogru-yanlis','eksik-kelime','adam-asmaca','bulmaca','cumle-kur']
BILGI={'tahta-yarisma':('🏆','Yarışma','Ünite özeti ve takımlarla bilgi yarışması.'),
 'dort-kose':('🧭','Dört Köşe','Herkes doğru cevabın köşesine geçer.'),
 'goze-al':('🎯','Göze Al','Takımlar puanını göze alıp soruyu cevaplar.'),
 'puan-tablosu':('📋','Puan Tablosu','Takımlar panodan puanlı soru seçer.'),
 'cevap-panosu':('📣','Cevap Panosu','Sınıfın vereceği cevapları panoda açın.'),
 'penalti':('⚽','Penaltı Atışı','Doğru cevap verip golü at.'),
 'carkifelek':('🎡','Çarkıfelek','Çarkı çevir, soruyu bil, puanı topla.'),
 'resim-acma':('🖼️','Resim Açma','Bildikçe resmin parçaları açılır.'),
 'halat-cekme':('🪢','Halat Çekme','İki takım doğru cevapla halatı çeker.'),
 'ben-kimim':('❓','Ben Kimim?','İpuçlarından kim ya da ne olduğunu bul.'),
 'farkli-olani-bul':('🔎','Farklı Olanı Bul','Dördünden farklı olanı seç.'),
 'kacis-odasi':('🔐','Kaçış Odası','Bütün sınıf birlikte soruları çözüp kilitleri açar.'),
 'milyoner':('🏅','Milyoner Yarışması','Sorulara cevap verip ödül basamaklarını çık.'),
 'eslestir':('🔗','Eşleştir','Kavramları doğru açıklamalarıyla eşleştir.'),
 'hafiza-kartlari':('🧠','Hafıza Kartları','Kartları çevir, eşlerini bul.'),
 'dogru-yanlis':('⚖️','Doğru mu Yanlış mı?','Cümle doğru mu, yanlış mı? Hızlı karar ver.'),
 'kelime-avi':('🔍','Kelime Avı','Harf tablosunda gizli kelimeleri bul.'),
 'eksik-kelime':('✏️','Eksik Kelime','Cümledeki boşluğa doğru kelimeyi yerleştir.'),
 'bulmaca':('🧩','Bulmaca','Tanımlardan yola çıkıp bulmacayı çöz.'),
 'adam-asmaca':('🔤','Adam Asmaca','Harf harf tahmin edip kelimeyi bul.'),
 'cumle-kur':('📝','Cümle Kur','Karışık kelimeleri sıraya koyup cümleyi kur.'),
 'yarisma':('🏆','Yarışma','Takımlar soruları sırayla cevaplayıp puan toplar.'),
 'cevabi-yaz':('⌨️','Cevabı Yaz','Cevabı klavyeyle yaz.')}
A='<script id="oyun-verisi" type="application/json">'
def veri(x):
  i=x.find(A)+len(A); return i,x.find('</script>',i)
a=open("/mnt/project-files/v25-bekleyen/Oyun Atölyesi - asıl kopya (v25 bekleyen).html",encoding='utf-8').read()
i,j=veri(a); OY=json.loads(a[i:j])['kitaplik']['oyunlar']
from yeni_oyunlar import uret
OY=OY+uret(OY)
# motor: yayındaki v23, kütüphane verisi boş
m=a
i,j=veri(m); motor=m[:i]+'@@OYUN@@'+m[j:]
motor=motor.replace('<script src="oyunlarim/kitaplik.js"></script>','',1)
motor=motor.replace('</head>','<style>[data-act="duzenle"],[data-act="paylasAc"]{display:none!important}</style></head>',1)
assert motor.count('@@OYUN@@')==1
MOTOR_B64=base64.b64encode(motor.encode()).decode()

SEC_CSS='''<style id="oaStil">.tab.ex.ya{display:none!important}.tab.ex.oy{background:#ffe3cf;color:#8a3a12;box-shadow:0 5px 0 #b8501f}.tab.ex.oy.on{background:linear-gradient(160deg,#f4934f,#c9481f);color:#fff;box-shadow:0 8px 0 #8f3414}
.oa-izgara{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:1.1rem}
.oa-kart{all:unset;box-sizing:border-box;cursor:pointer;display:flex;flex-direction:column;align-items:center;text-align:center;gap:.5rem;background:var(--card,#fff);border:3px solid var(--line,#cfd8e6);border-radius:1.2rem;padding:.9rem .9rem;box-shadow:0 .45rem 0 var(--line,#cfd8e6),0 .9rem 1.4rem rgba(20,60,90,.15);transition:transform .15s}
.oa-kart:hover{transform:translateY(-4px)}.oa-kart:active{transform:translateY(3px);box-shadow:0 .15rem 0 var(--line,#cfd8e6)}
.oa-kart .oa-s{flex:0 0 auto;width:3.4rem;height:3.4rem;border-radius:1rem;display:flex;align-items:center;justify-content:center;font-size:1.9rem;background:linear-gradient(160deg,#f6a35f,#c9481f);box-shadow:0 4px 0 #8f3414}
.oa-kart b{display:block;font-family:var(--f-display);font-size:1.15rem;color:var(--cini,#2d2178);line-height:1.15}
.oa-kart small{display:block;font-size:.8rem;margin-top:.1rem;opacity:.85;line-height:1.25}
.oa-izgara.oa-uc{grid-template-columns:repeat(3,minmax(0,1fr));gap:.9rem 1.2rem}.oa-uc .oa-kart{flex-direction:row;text-align:left;padding:.75rem 1rem;gap:.9rem}
@media (max-width:1100px){.oa-izgara{grid-template-columns:repeat(2,minmax(0,1fr))}.oa-kart{flex-direction:row;text-align:left}}</style>'''

def bolum(oyunlar):
  YA="(function(){var t=document.querySelector('.tab.ex.ya');if(!t)return;t.click();var o=document.querySelector('.tab.ex.oy');o&&o.classList.add('on')})()"
  def kart(gid,s):
    if s=='tahta-yarisma': return f'<button class="oa-kart" type="button" onclick="{YA}"><span class="oa-s">{BILGI[s][0]}</span><span><b>{BILGI[s][1]}</b><small>{BILGI[s][2]}</small></span></button>'
    return f'<button class="oa-kart" type="button" onclick="parent.postMessage({{oyunAc:\'{gid}\'}},\'*\')"><span class="oa-s">{BILGI[s][0]}</span><span><b>{BILGI[s][1]}</b><small>{BILGI[s][2]}</small></span></button>'
  def slayt(baslik,liste,ek=''): return ('        <div class="slide">\n'
   f'          <div class="ribbon"><span class="tag act">Oyun</span><h2>{baslik}</h2></div>\n'
   '          <p class="lead" style="margin:0">Bir oyuna dokunun; bitince üstteki <b>✕ Oyundan Çık</b> ile üniteye dönersiniz.</p>\n'
   f'          <div class="oa-izgara{ek}">{"".join(kart(g,s) for g,s in liste)}</div>\n        </div>\n')
  y=10
  return ('\n      <!-- ================= OYUNLAR (Oyun Atölyesi) ================= -->\n      <section class="sec" data-name="Oyunlar">\n'
   + slayt('Sınıf ve Takım Oyunları',oyunlar[:y]) + slayt('Bilgi ve Kelime Oyunları',oyunlar[y:],' oa-uc') + '      </section>\n')

def unite_yama(t,oyunlar):
  n0=len(t)
  t,c1=re.subn(r"('Yarışma':\['🏆','ya'\])",r"\1,'Oyunlar':['🎮','oy']",t)
  t,c2=re.subn(r"('Özet ve Yarışma'\])",r"\1.concat(['Oyunlar'])",t) if False else (t,0)
  t,c2=re.subn(r"(EXTN=\[[^\]]*?'Yarışma')",r"\1,'Oyunlar'",t)
  t,c3=re.subn(r"(var EXS=\{[^}]*?'Yarışma':1)",r"\1,'Oyunlar':1",t)
  assert c1>=1 and c2>=1 and c3>=1,(c1,c2,c3)
  # son bölümün sonuna ekle
  ms=list(re.finditer(r'<section class="sec" data-name="([^"]+)"',t))
  son=ms[-1]; assert son.group(1) in ('Yarışma','Özet ve Yarışma'),son.group(1)
  e=t.find('</section>',son.end()); assert t.find('<section',son.end(),e)<0
  e+=len('</section>')
  t=t[:e]+bolum(oyunlar)+t[e:]
  t=t.replace('</head>',SEC_CSS+'</head>',1)
  return t,(c1,c2,c3)

HUB_JS=r'''<script id="oaVeri" type="application/json">@@V@@</script>
<div id="oaKat" hidden><iframe id="oaCer" allow="fullscreen" allowfullscreen title="Oyun"></iframe><button id="oaKapat" type="button">✕ Oyundan Çık</button></div>
<style>#oaKat{position:fixed;inset:0;z-index:60;background:#1c1450}#oaKat[hidden]{display:none}#oaCer{position:absolute;inset:0;width:100%;height:100%;border:0}
#oaKapat{position:absolute;top:8px;left:50%;transform:translateX(-50%);z-index:2;border:0;cursor:pointer;font-family:inherit;font-weight:800;font-size:1rem;height:42px;padding:0 1rem;border-radius:12px;color:#fff;background:linear-gradient(180deg,#e0566f,#9c2a41);box-shadow:inset 0 2px 0 rgba(255,255,255,.35),0 0 0 2px #fff,0 4px 0 rgba(0,0,0,.4)}</style>
<script>
var OA="@@M@@";
(function(){var MOT=null,OG=null;
function ac(gid){try{if(!OG)OG=JSON.parse(document.getElementById('oaVeri').textContent);var v=OG[gid];if(!v)return;
 if(!MOT)MOT=dec(OA);var ld=document.getElementById('ld');ld.classList.add('on');
 var f=document.getElementById('oaCer');f.onload=function(){ld.classList.remove('on')};
 f.srcdoc=MOT.replace('@@OYUN@@',function(){return JSON.stringify(v).replace(/</g,'\\u003c')});
 document.getElementById('oaKat').hidden=false;}catch(e){console.warn(e)}}
function kapa(){var k=document.getElementById('oaKat');k.hidden=true;document.getElementById('oaCer').srcdoc='';var f=frames[cur];f&&f.contentWindow&&f.contentWindow.focus()}
document.getElementById('oaKapat').onclick=kapa;
window.addEventListener('message',function(e){if(e.data&&e.data.oyunAc)ac(e.data.oyunAc)});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!document.getElementById('oaKat').hidden&&!document.fullscreenElement)kapa()});
})();
</script>
'''
OLD_BUILD = ("var dz=el('div','bd-dice');var die=el('div','bd-die','\U0001F3B2');var rb=el('button','bd-roll','\U0001F3B2 Zar At');dz.appendChild(die);dz.appendChild(rb);side.appendChild(dz);\n"
 " var qb=el('div','bd-q','<div class=\"hint\">S\u0131radaki tak\u0131m zar ats\u0131n.</div>');side.appendChild(qb);")
NEW_BUILD = ("var dz=el('div','bd-dice');var rb=el('button','bd-roll','\u25B6\uFE0F Soruyu G\xF6r');dz.appendChild(rb);side.appendChild(dz);\n"
 " var qb=el('div','bd-q','<div class=\"hint\">S\u0131radaki tak\u0131m soruyu g\xF6rs\xFCn.</div>');side.appendChild(qb);")
OLD_NEXT = "qb.innerHTML='<div class=\"hint\">\U0001F3B2 S\u0131ra '+T[t]+' tak\u0131m\u0131nda. Zar at\u0131n!</div>'"
NEW_NEXT = "qb.innerHTML='<div class=\"hint\">\u25B6\uFE0F S\u0131ra '+T[t]+' tak\u0131m\u0131nda. Soruyu g\xF6r\xFCn!</div>'"
OLD_CLICK = ("rb.onclick=function(){if(busy||over)return;busy=true;rb.disabled=true;snd('roll');die.classList.remove('roll');void die.offsetWidth;die.classList.add('roll');var n=1+Math.floor(Math.random()*3);\n"
 "  var spin=0,iv=setInterval(function(){die.textContent=1+Math.floor(Math.random()*3);if(++spin>6){clearInterval(iv);die.textContent=n;ask(n)}},80)};")
NEW_CLICK = "rb.onclick=function(){if(busy||over)return;busy=true;rb.disabled=true;ask(2)};"
OLD_TAG = "<span class=\"tag act px-tag\">\U0001F3B2 Tak\u0131m Oyunu</span>"
NEW_TAG = "<span class=\"tag act px-tag\">\U0001F91D Tak\u0131m Oyunu</span>"
def zar_kaldir(t):
  n=t.count(OLD_BUILD)
  if not n: return t,0
  assert t.count(OLD_NEXT)==n and t.count(OLD_CLICK)==n and t.count(OLD_TAG)==n, (n,t.count(OLD_NEXT),t.count(OLD_CLICK),t.count(OLD_TAG))
  t=t.replace(OLD_BUILD,NEW_BUILD).replace(OLD_NEXT,NEW_NEXT).replace(OLD_CLICK,NEW_CLICK).replace(OLD_TAG,NEW_TAG)
  return t,n

def hub(src,dst,onek,V,LB):
  s=open(src,encoding='utf-8').read()
  UN=json.loads(re.search(r'var UN=(.*?);',s).group(1))
  OG={}; rap=[]
  def drep(mm):
    k=int(mm.group(1)); b=mm.group(2)
    u=base64.b64decode(b).decode()
    t=ac(u)
    no=UN[k]['n']; kl=f'{onek}-{no}'
    g={o['veri']['sablon']:o for o in OY if o['klasor']==kl}
    oy=[(('-' if x=='tahta-yarisma' else g[x]['id']),x) for x in SEC]
    for gid,x in oy:
      if gid!='-': OG[gid]=g[x]['veri']
    t2,c=unite_yama(t,oy); rap.append((kl,len(oy),c))
    u2=kapa(u,t2)
    return f'{k}:"{base64.b64encode(u2.encode()).decode()}"'
  s=re.sub(r'(\d+):"([A-Za-z0-9+/=]{1000,})"',drep,s)
  assert len(rap)==len(UN),rap
  hj=HUB_JS.replace('@@V@@',json.dumps(OG,ensure_ascii=False).replace('<','\\u003c')).replace('@@M@@',MOTOR_B64)
  i=s.rfind('</body>'); s=s[:i]+hj+s[i:]
  s,c=re.subn(r"var V='\d+',LB='[^']*'",f"var V='{V}',LB='{LB}'",s); assert c==1
  open(dst,'w',encoding='utf-8').write(s)
  return rap,len(s)
if __name__=='__main__':
  import os
  V=sys.argv[1]; LB=sys.argv[2]
  U='/tmp/at/yeni48/'
  for f,o in [('DKAB/4_Sinif_DKAB_Tum_Uniteler.html','dkab-4'),('DKAB/5_Sinif_DKAB_Tum_Uniteler.html','dkab-5'),('DKAB/6_Sinif_DKAB_Tum_Uniteler.html','dkab-6'),('DKAB/7_Sinif_DKAB_Tum_Uniteler.html','dkab-7'),('DKAB/8_Sinif_DKAB_Tum_Uniteler.html','dkab-8'),('PEYGAMBERIMIZIN HAYATI/Peygamberimizin_Hayati_6_Sinif_Tum_Uniteler.html','ph-6')]:
    os.makedirs('/tmp/at/out48/'+os.path.dirname(f),exist_ok=True)
    print(f,hub(U+f,'/tmp/at/out48/'+f,o,V,LB))
