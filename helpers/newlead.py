# exec after all.py. Create a DC lead from a Mastermind Acquire prospect, send opt-in, compose email (not sent).
def nl_create(first, last, phone, email, addr, city, zipc, year, model, comment):
    dc_tab(); goto_url('https://app.drivecentric.com/#/workplan2/me'); time.sleep(4)
    if 'Best Contact Method' in js('document.body.innerText'):
        click_at_xy(1371,69); time.sleep(2); goto_url('https://app.drivecentric.com/#/workplan2/me'); time.sleep(5)
        if 'Best Contact Method' in js('document.body.innerText'): return 'PANEL OPEN - ABORT'
    click_at_xy(997,30); time.sleep(3)
    ph=js("[...document.querySelectorAll('input')].filter(e=>e.offsetParent).map(e=>e.placeholder)") or []
    if 'First Name' not in ph or 'Phone' not in ph: return 'ADD PANE NOT OPEN - ABORT'
    for (x,y),v in [((497,212),first),((700,212),last),((903,212),phone),((1106,212),email)]:
        click_at_xy(x,y); time.sleep(0.4); cdp('Input.insertText', text=v); time.sleep(0.6)
    time.sleep(4)
    if 'No matches' not in js('document.body.innerText'): return 'DUP?'
    click_at_xy(1254,212); time.sleep(4)
    for (x,y),v in [((420,413),addr),((230,509),city),((608,509),zipc)]:
        click_at_xy(x,y); time.sleep(0.4); cdp('Input.insertText', text=v); time.sleep(0.5)
    click_at_xy(877,221); time.sleep(1.5); click_at_xy(800,364); time.sleep(1.5)
    click_at_xy(1160,221); time.sleep(1.5); click_at_xy(1088,330); time.sleep(1.5)
    click_at_xy(945,331); time.sleep(2.5)
    click_at_xy(530,167); time.sleep(1.2); click_at_xy(480,222); time.sleep(1.2)
    for (x,y),v in [((530,261),year),((719,261),'Volkswagen'),((908,261),model),((720,670),comment)]:
        click_at_xy(x,y); time.sleep(0.5); cdp('Input.insertText', text=v); time.sleep(0.8)
    click_at_xy(944,798); time.sleep(2.5)
    t=js('document.body.innerText')
    if 'Campaign' not in t or 'Acquisition' not in t: return 'SOURCE NOT SET'
    click_at_xy(1235,792); time.sleep(8)
    s=js('document.body.innerText')
    return 'CREATED' if ('New Customer • Today' in s and last in s) else 'NOT VERIFIED'
def nl_optin():
    click_leaf('TEXT'); time.sleep(7)
    t=js('document.body.innerText')
    if 'OPT IN' not in t: return 'NO OPT IN BUTTON'
    r=js("""(()=>{const e=[...document.querySelectorAll('button,*')].filter(x=>x.innerText&&x.innerText.trim()=='OPT IN'&&x.offsetParent); const b=e[e.length-1]; const r=b.getBoundingClientRect(); return [r.x+r.width/2,r.y+r.height/2]})()""")
    click_at_xy(r[0],r[1]); time.sleep(6)
    t=js('document.body.innerText')
    if 'opted out' in t.lower(): return 'OPTED OUT'
    return 'PENDING' if 'PENDING: 1' in t else 'NOT VERIFIED'
