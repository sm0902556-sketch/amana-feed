# بناء النسخة التجريبية من index.html — بيانات وهمية ومن غير أي اتصال بالسيرفر
# المبرمج محمد سعيد 01123840671
import base64, re, sys, os
ROOT=sys.argv[1]; LIBS=sys.argv[2]; OUT=sys.argv[3]
src = open(os.path.join(ROOT,'index.html'), encoding='utf-8').read()
s = src

def rep(old, new, count=None):
    global s
    n = s.count(old)
    if n == 0:
        sys.exit('NOT FOUND: ' + old[:80])
    if count is not None and n != count:
        sys.exit(f'COUNT {n} != {count}: ' + old[:80])
    s = s.replace(old, new)

BANNER_SVG = r'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 853" width="1280" height="853">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f9f1de"/><stop offset="1" stop-color="#efe0b8"/></linearGradient>
<linearGradient id="lf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3f7a45"/><stop offset="1" stop-color="#1f4224"/></linearGradient>
<g id="w" fill="#d9a93e" stroke="#8a6420" stroke-width="2"><path d="M0 120V-60" stroke="#e9c46a" stroke-width="5" fill="none"/><ellipse cx="0" cy="-72" rx="9" ry="18"/><ellipse cx="-14" cy="-44" rx="9" ry="18" transform="rotate(-30 -14 -44)"/><ellipse cx="14" cy="-44" rx="9" ry="18" transform="rotate(30 14 -44)"/><ellipse cx="-14" cy="-14" rx="9" ry="18" transform="rotate(-30 -14 -14)"/><ellipse cx="14" cy="-14" rx="9" ry="18" transform="rotate(30 14 -14)"/><ellipse cx="-14" cy="16" rx="9" ry="18" transform="rotate(-30 -14 16)"/><ellipse cx="14" cy="16" rx="9" ry="18" transform="rotate(30 14 16)"/></g>
</defs>
<rect width="1280" height="853" fill="url(#bg)"/>
<path d="M0 0H520Q440 420 560 853H0Z" fill="url(#lf)"/>
<use href="#w" transform="translate(150 380) scale(1.6)"/>
<use href="#w" transform="translate(270 340) scale(1.9)"/>
<use href="#w" transform="translate(390 390) scale(1.5)"/>
<circle cx="270" cy="620" r="105" fill="#f6e7c1" stroke="#c99a3b" stroke-width="10"/>
<g fill="#a8552f"><circle cx="235" cy="600" r="16"/><circle cx="270" cy="590" r="16"/><circle cx="305" cy="600" r="16"/><circle cx="220" cy="635" r="16"/><circle cx="255" cy="630" r="16"/><circle cx="290" cy="630" r="16"/><circle cx="322" cy="638" r="16"/><circle cx="245" cy="665" r="16"/><circle cx="282" cy="665" r="16"/></g>
<g font-family="Tahoma, Arial, sans-serif" text-anchor="middle" direction="rtl">
<text x="870" y="125" font-size="100" font-weight="bold" fill="#b3261e">اسم المصنع</text>
<text x="870" y="205" font-size="52" font-weight="bold" fill="#1f4224">لخلط وتجارة الأعلاف</text>
<line x1="640" y1="283" x2="780" y2="283" stroke="#c99a3b" stroke-width="4"/><line x1="960" y1="283" x2="1100" y2="283" stroke="#c99a3b" stroke-width="4"/>
<text x="870" y="296" font-size="40" font-weight="bold" fill="#2f5d34">تحت إدارة</text>
<rect x="690" y="560" width="360" height="74" rx="37" fill="#b3261e"/>
<text x="870" y="610" font-size="38" font-weight="bold" fill="#fff">الثقة عنوان النجاح</text>
</g>
<rect y="742" width="1280" height="111" fill="#111"/>
</svg>
'''

NAME = 'مصنع الأعلاف'
SUB = 'نسخة تجريبية'

# ---- الاسم والعنوان
rep('<title>مصنع الأمانة للأعلاف</title>', f'<title>{NAME} — {SUB}</title>')
rep('<h1>مصنع الأمانة</h1><h3>للأعلاف</h3>', f'<h1>{NAME}</h1><h3>{SUB}</h3>')
rep('<h1 id="hName">مصنع الأمانة</h1><small id="hSub">للأعلاف</small>', f'<h1 id="hName">{NAME}</h1><small id="hSub">{SUB}</small>')
rep('<h2>مصنع الأمانة</h2><p class="muted">تسجيل الدخول</p>', f'<h2>{NAME}</h2><p class="muted">تسجيل الدخول</p>')
rep("if(db.settings.name==='مدشة الأمانة'){db.settings.name='مصنع الأمانة';db.settings.sub='للأعلاف'}", '')
rep("db.settings.name||'مصنع الأمانة'", f"db.settings.name||'{NAME}'")
rep("$('#s1').value.trim()||'مصنع الأمانة'", f"$('#s1').value.trim()||'{NAME}'")

# ---- بيانات المصنع الافتراضية (وهمية)
rep("settings:{name:'مصنع الأمانة',sub:'للأعلاف',owner:'الحاج راضي',phone:'01116729088',mgr:'الحاج راضي / 01116729088\\nأ. محمد نصر / 01140347001',tax:'س.ت / 45766\\nب.ض / 340/353/287',address:'',footer:'شكراً لتعاملكم معنا'}",
    f"settings:{{name:'{NAME}',sub:'{SUB}',owner:'صاحب المصنع',phone:'01000000001',mgr:'صاحب المصنع / 01000000001\\nمدير المصنع / 01000000002',tax:'س.ت / 00000\\nب.ض / 000/000/000',address:'العنوان',footer:'شكراً لتعاملكم معنا'}}")
rep("[{n:'الحاج / راضي عبد الفتاح',ph:'01116729088'},{n:'أ / محمد نصر عبد الفتاح',ph:'01140347001'},{n:'',ph:'01025296122'},{n:'',ph:'01090047086'}]",
    "[{n:'الحاج / صاحب المصنع',ph:'01000000001'},{n:'أ / مدير المصنع',ph:'01000000002'},{n:'',ph:'01000000003'},{n:'',ph:'01000000004'}]")

# ---- بيانات تجريبية وهمية
rep("parties:[], invoices:[], cash:[], mfg:[], log:[], seq:{sale:0,purchase:0}",
    "parties:[], invoices:[], cash:[], mfg:[], log:[], seq:{sale:0,purchase:0}, _demo:1")
rep("function uid(){", r"""function demoSeed(d){
  const dt=k=>{const x=new Date(Date.now()-k*864e5);return x.getFullYear()+'-'+String(x.getMonth()+1).padStart(2,'0')+'-'+String(x.getDate()).padStart(2,'0')};
  const I=c=>d.items.find(x=>x.code===c);
  [['1002',8000],['1003',3000],['1004',4000],['1005',1500],['1007',40],['1011',25],['1012',500],['1013',20],['1026',10]].forEach(([c,q])=>I(c).openQty=q);
  const P=(type,code,name,phone,opening)=>{const p={id:'dm'+code,type,code:String(code),name,phone,address:'',opening};d.parties.push(p);return p.id};
  const c1=P('customer',1001,'مزرعة الخير للدواجن','01000000011',0),c2=P('customer',1002,'محمد عبد الله','01000000012',2500),
        c3=P('customer',1003,'مزرعة الفجر','01000000013',0),c4=P('customer',1004,'سيد إبراهيم','01000000014',0),
        s1=P('supplier',1005,'شركة توريد الذرة','01000000021',0),s2=P('supplier',1006,'مورد الصويا والنخالة','01000000022',0),
        p1=P('partner',1007,'الشريك الأول','',500000),p2=P('partner',1008,'الشريك التاني','',300000);
  const L=(c,qty,price)=>{const it=I(c);return {itemId:it.id,code:it.code,name:it.name,unit:it.unit,qty,price,disc:0}};
  const inv=(type,k,partyId,lines,paid,discount)=>{d.seq[type]=(d.seq[type]||0)+1;d.invoices.push({id:'di'+type+d.seq[type],type,no:d.seq[type],date:dt(k),due:'',partyId,lines,discount:discount||0,paid,agent:'',notes:''})};
  inv('purchase',20,s1,[L('1002',5000,15)],50000);
  inv('purchase',18,s2,[L('1003',2000,26),L('1004',2000,14.75)],60000);
  inv('sale',15,c1,[L('1002',1500,16.5),L('1003',500,28),L('1011',5,175),L('1015',10,75)],30000);
  inv('sale',12,c2,[L('1004',800,15.8),L('1012',100,2.5)],10000,140);
  inv('sale',9,'',[L('1002',300,16.5),L('1013',2,180)],5310);
  inv('sale',6,c3,[L('1002',2000,16.5),L('1003',700,28),L('1007',6,60),L('1014',8,75)],25000);
  inv('sale',3,c4,[L('1005',300,22),L('1026',2,500)],4000);
  inv('sale',1,c1,[L('1002',1000,16.5),L('1004',500,15.8),L('1015',5,75)],15000);
  d.seq.cash=300000;const C=(k,dir,amount,partyId,kind,note)=>{d.seq.cash++;d.cash.push({id:'dc'+d.seq.cash,no:d.seq.cash,date:dt(k),dir,amount,note:note||'',partyId,kind})};
  C(10,'in',8000,c1,'collect');C(5,'in',3000,c2,'collect');C(7,'out',15000,s1,'pay');C(4,'out',1200,'','expense','كهربا');C(2,'out',3500,'','expense','أجور عمال');C(8,'out',5000,p2,'drawings');
  d.log.unshift({id:'dl1',d:new Date().toISOString(),m:'بيانات تجريبية وهمية للعرض'});
  return d}
function uid(){""")
rep("function load(){try{const s=localStorage.getItem(KEY);db=s?JSON.parse(s):defaultDB()}catch(e){db=defaultDB()}",
    "function load(){try{const s=localStorage.getItem(KEY);db=s?JSON.parse(s):demoSeed(defaultDB())}catch(e){db=demoSeed(defaultDB())}")
# مسح كل البيانات يرجّع برنامج فاضي (من غير البيانات الوهمية) عادي

# ---- مفاتيح تخزين منفصلة عن البرنامج الأصلي
s = s.replace("'amana_", "'amana_demo_")

# ---- فصل السيرفر والمزامنة والتحديث
s = re.sub(r"const SCRIPT_URL='[^']*';[^\n]*", "const SCRIPT_URL='demo'; // نسخة تجريبية: مفيش سيرفر", s)
rep("const APK_URL='https://github.com/sm0902556-sketch/amana-feed/releases/latest/download/amana.apk';",
    "const APK_URL='https://wa.me/201123840671';")
rep("if('serviceWorker' in navigator&&location.protocol.startsWith('http')){", "if(false){")
assert 'script.google.com/macros/s/AKfy' not in s and 'sm0902556' not in s

# ---- الأيقونات والبانر جوه الملف
b64 = lambda p, m: f"data:{m};base64," + base64.b64encode(open(p, 'rb').read()).decode()
icon = b64(os.path.join(ROOT,'icon-192.png'), 'image/png')
rep('<link rel="manifest" href="manifest.json">\n', '')
s = s.replace('href="icon-192.png"', f'href="{icon}"')
banner = BANNER_SVG
rep("const BANNER='banner.jpg';", "const BANNER='data:image/svg+xml;base64," + base64.b64encode(banner.encode()).decode() + "';")

# ---- مكتبات الـ PDF جوه الملف (تشتغل من غير نت)
for url, path in [('https://cdn.jsdelivr.net/npm/jspdf@2.5.2/dist/jspdf.umd.min.js', os.path.join(LIBS,'jspdf/dist/jspdf.umd.min.js')),
                  ('https://cdn.jsdelivr.net/npm/html-to-image@1.11.11/dist/html-to-image.js', os.path.join(LIBS,'html-to-image/dist/html-to-image.js'))]:
    code = open(path, encoding='utf-8').read().replace('</script', '<\\/script')
    rep(f'<script src="{url}"></script>', f'<script>{code}</script>')

# ---- شريط "نسخة تجريبية" تحت الهيدر
rep('</header>', '</header>\n<div id="demoRib" style="background:#b8860b;color:#fff;text-align:center;font-size:12.5px;padding:6px 8px;font-weight:bold">🧪 نسخة تجريبية للعرض — كل البيانات وهمية — للشراء: المبرمج محمد سعيد <a href="https://wa.me/201123840671" style="color:#fff">01123840671</a></div>', 1)
# ---- تعطيل أي اتصال (آخر تعريف للدالة هو اللي بيشتغل)
OVR = r"""
/* ===== نسخة تجريبية: مفيش اتصال بأي سيرفر ===== */
async function gsCall(){throw new Error('مش متاحة في النسخة التجريبية')}
async function syncNow(){syncSt('')}
async function checkUpdate(manual){if(manual)toast('النسخة التجريبية مفيهاش تحديثات')}
function autoUpdate(){}
async function applyUpdate(){}
async function uploadTG(){return null}
async function uploadGmail(){return null}
function scheduleSync(){}
async function loadUsers(){const box=$('#usersBox');if(box)box.innerHTML='<p class="muted">🔒 المستخدمين والمزامنة بين الموبايل والكمبيوتر شغالين في النسخة الكاملة بس.</p>'}
function showGate(){const g=$('#gate');if(g)g.style.display='none'}
</script>
</body>"""
idx = s.rfind('</script>\n</body>')
assert idx > 0
s = s[:idx] + OVR.lstrip('\n') + s[idx+len('</script>\n</body>'):]

for bad in ['راضي', 'نصر', '01116729088', '01140347001', '01025296122', '01090047086', '45766', 'الأمانة', 'AKfycb']:
    assert bad not in s, bad
open(OUT, 'w', encoding='utf-8').write(s)
print('ok', len(s))
