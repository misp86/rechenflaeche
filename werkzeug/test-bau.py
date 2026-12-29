#!/usr/bin/env python3
"""Baut test/index.html aus der normalen index.html plus Modul Buchaufgaben.
Aufruf: python3 werkzeug/test-bau.py <Testnummer>
Alle Speichernamen werden getrennt. Bricht ab, wenn eine Stelle nicht mehr passt."""
import json, re, sys
from pathlib import Path

W = Path(__file__).resolve().parent
R = W.parent
NR = sys.argv[1]
s = (R / 'index.html').read_text('utf-8')
grund = re.search(r'Version (\d\d\.\d\d\.\d{4} \(\d+\))', s).group(1)


def t(alt, neu, n=1):
    global s
    if s.count(alt) != n:
        sys.exit(f'{s.count(alt)} statt {n} Treffer: {alt[:90]}')
    s = s.replace(alt, neu)


# Getrennter Speicher
t('localStorage.karo_n', 'localStorage.rftest_n', 4)
t("localStorage.removeItem('karo_n')", "localStorage.removeItem('rftest_n')", s.count("localStorage.removeItem('karo_n')"))
t('localStorage.karo', 'localStorage.rftest', 2)
t("ORT='karo_nc',MERK='karo_ncc',ROOT='Rechenflaeche'", "ORT='rftest_nc',MERK='rftest_ncc',ROOT='Rechenflaeche-Testversion'")
t("e.key==='karo_nc'", "e.key==='rftest_nc'")
t("locks.request('karo_nc'", "locks.request('rftest_nc'")
t("locks.request('karo_ord'", "locks.request('rftest_ord'")
t("indexedDB.open('karo',3)", "indexedDB.open('rftest',3)")
t("indexedDB.open('karo_v',2)", "indexedDB.open('rftest_v',2)")
t("indexedDB.open('karo_o',1)", "indexedDB.open('rftest_o',1)")
t("new BroadcastChannel('karo')", "new BroadcastChannel('rftest')")
# Die Ordner-Kopie bleibt aus, sonst könnte jemand den Ordner der echten Version wählen
t("const OD=eigen&&'showDirectoryPicker'in window", 'const OD=false')
t("'Rechenflaeche-Sicherung-'", "'Rechenflaeche-Test-Sicherung-'")

# Gemeinsame Dateien liegen eine Ebene höher
s = re.sub(r'url\(([a-z]+(?:-\d+)?\.woff2)\)', r'url(../\1)', s)
t('src="pdf.min.js"', 'src="../pdf.min.js"')
t("workerSrc='pdf.worker.min.js'", "workerSrc='../pdf.worker.min.js'", 2)
t('href="LIZENZEN.txt"', 'href="../LIZENZEN.txt"')
t('href="nextcloud-test/"', 'href="../nextcloud-test/"')
t('href="icon-192.png"', 'href="../icon-192.png"', 2)
t('<title>Rechenfläche</title>', '<title>Rechenfläche TEST</title><meta name="robots" content="noindex">')
t('Version ' + grund + '.', f'Testversion {NR}, aufgebaut auf Version {grund}.')
t('<div id="tl"></div></nav>', '<div id="tl"></div><b id="tst">TEST</b></nav>')

# Modul Buchaufgaben
t('</style><style id="prs">', (W / 'aufgaben.css').read_text('utf-8') + '</style><style id="prs">')
t('</div>\n<div id="km" hidden', (W / 'aufgaben.html').read_text('utf-8') + '</div>\n<div id="km" hidden')
# Kettensymbol neben Rückgängig, geteilte Ansicht im Lösungsheft
t('<button id="redo" aria-label="Wiederholen"><svg width="24" height="24" viewBox="0 0 24 24"><path d="m16 5 4 4-4 4M20 9H10a5 5 0 0 0 0 10h3"/></svg></button>', '<button id="redo" aria-label="Wiederholen"><svg width="24" height="24" viewBox="0 0 24 24"><path d="m16 5 4 4-4 4M20 9H10a5 5 0 0 0 0 10h3"/></svg></button><button id="kob" hidden aria-pressed="false"><svg width="24" height="24" viewBox="0 0 24 24"><path d="M10 14a4 4 0 0 0 5.7 0l3.3-3.3a4 4 0 0 0-5.7-5.7L12 6.3M14 10a4 4 0 0 0-5.7 0L5 13.3A4 4 0 0 0 10.7 19l1.3-1.3"/></svg></button>')
t('const blattLay=()=>{const d=stOf(A,A.kp).d;', 'const blattLay=()=>{const d=!amNeben()&&stOf(A,A.kp).d;')
t("LA='d'}if(stOf(A,A.kp).d){", "LA='d'}if(stOf(A,A.kp).d&&!amNeben()){")
# Lösungs-PDF aus dem Skill bringt seine Positionsliste mit
t("let w=null;try{w=await wahl(", "const pl=await amPl(id,f.name);if(pl){if(pl==='ab'&&!same){DK.delete(id);await delFile(id)}$('dr').hidden=true;return}let w=null;try{w=await wahl(")
t('// ---------- Start\n', (W / 'aufgaben.js').read_text('utf-8') + (W / 'test-start.js').read_text('utf-8') + '// ---------- Start\n')
t("ui=e=>e.target.closest('.lzs,#sr", "ui=e=>amUi(e)||e.target.closest('.lzs,#sr")
t("e.target.closest('.lzs,#sr,#lz1,#cov,.pb,#pgb,#cf,#empty,#eb,.tl,#pk'))return;", "e.target.closest('.am,.lzs,#sr,#lz1,#cov,.pb,#pgb,#cf,#empty,#eb,.tl,#pk'))return;", 2)
t('const libPut=()=>put(', 'const libPut=()=>(amNeu(),put(')
t("toast('Die Bibliothek konnte nicht gespeichert werden.'));", "toast('Die Bibliothek konnte nicht gespeichert werden.')));")
t(' nbListe();nbNav();nbVor()}', ' nbListe();nbNav();nbVor();amTabs()}')
t(" if(ZWI)K1.append(w('ein','Einfügen'", " if(!da&&p.k==='s')amKm(K1,w,m);if(ZWI)K1.append(w('ein','Einfügen'")
i = s.index('const lzSeiten=()=>{')
j = s.index('\n// ---------- Vorschaubild zu einem Lesezeichen', i)
assert s[i:j].endswith('}};')
s = s[:j - 2] + ';amSeiten()};' + s[j:]
t('if(IPAD&&!alsApp())inHome(()=>inEin(0));else inEin(0)', 'amStart()')

for rest in ("'karo_", 'localStorage.karo', "open('karo", "Channel('karo"):
    if rest in s:
        sys.exit('Speichername nicht getrennt: ' + rest)
T = R / 'test'
T.mkdir(exist_ok=True)
(T / 'index.html').write_text(s, 'utf-8')

m = json.loads((R / 'manifest.webmanifest').read_text('utf-8'))
m.update(name='Rechenfläche TEST', short_name='Rechenfl. TEST', id='./', theme_color='#7a4b00')
for x in m['icons']:
    x['src'] = '../' + x['src']
(T / 'manifest.webmanifest').write_text(json.dumps(m, ensure_ascii=False, indent=1), 'utf-8')

w = (R / 'sw.js').read_text('utf-8')
w, n = re.subn(r"const V='[^']*'", f"const V='rftest-{NR} ({grund})'", w)
L = json.loads(re.search(r'F=(\[.*?\])', w).group(1))
w = w.replace(re.search(r'F=(\[.*?\])', w).group(0), 'F=' + json.dumps([f if f in ('./', 'manifest.webmanifest') else '../' + f for f in L]))
assert n == 1 and w.count("startsWith('karo-')") == 1
(T / 'sw.js').write_text(w.replace("startsWith('karo-')", "startsWith('rftest-')"), 'utf-8')
print('Testversion', NR, 'auf Grundlage', grund)
