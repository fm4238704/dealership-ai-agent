# exec after all.py + newlead.py + newlead3.py. Placeholder-fill stage1 (16:20/17:20 recipe). Then nl_finish in the NEXT call.
def _ph_fill(ph, v):
    ok = js("""(()=>{const e=[...document.querySelectorAll('input')].find(x=>x.offsetParent&&x.placeholder==%s); if(!e) return false; e.focus(); e.select(); return true;})()""" % json.dumps(ph))
    if not ok: return False
    cdp('Input.insertText', text=v); time.sleep(0.5)
    return True

def nl_stage1b(first, last, phone10, email, addr, city, zipc):
    cdp('Emulation.setDeviceMetricsOverride', width=1440, height=900, deviceScaleFactor=1, mobile=False)
    dc_tab(); goto_url('https://app.drivecentric.com/#/workplan2/me'); time.sleep(5)
    if 'Best Contact Method' in js('document.body.innerText'):
        click_at_xy(1371,69); time.sleep(2)
        if 'Best Contact Method' in js('document.body.innerText'): return 'PANEL OPEN - ABORT'
    click_at_xy(997,30); time.sleep(3)
    for ph,v in [('First Name',first),('Last Name',last),('Phone',phone10),('Email',email)]:
        if not _ph_fill(ph,v): return 'NO INPUT '+ph
    t=''
    for _ in range(15):
        time.sleep(1); t=js('document.body.innerText')
        if 'No matches' in t: break
    if 'No matches' not in t: return 'DUP/MATCH FOUND - not created'
    click_at_xy(1254,212); time.sleep(5)
    if 'Customer Details' not in js('document.body.innerText'): return 'SCREEN2 MISSING'
    for ph,v in [('Address',addr),('City',city),('Zip Code',zipc)]:
        if not _ph_fill(ph,v): return 'NO INPUT '+ph
    click_at_xy(877,221); time.sleep(2); click_at_xy(800,364); time.sleep(2)
    vals=js("[...document.querySelectorAll('input')].filter(e=>e.offsetParent).map(e=>e.value)") or []
    if last not in vals: return 'FORM LOST after Source'
    click_at_xy(1160,221); time.sleep(2.5); click_at_xy(1088,330); time.sleep(3)
    vals=js("[...document.querySelectorAll('input')].filter(e=>e.offsetParent).map(e=>e.value)") or []
    t=js('document.body.innerText')
    if last not in vals: return 'FORM LOST after Description'
    return 'STAGE1 OK' if ('Campaign' in t and 'Acquisition' in t) else 'STAGE1 SOURCE NOT SET'
