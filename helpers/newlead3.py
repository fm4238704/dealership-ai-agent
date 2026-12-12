# exec after all.py + newlead.py. Two-call lead creation (one-call nl_full fails at the vehicle pane).
# Call 1: nl_stage1(...)  Call 2: nl_finish(...)
def nl_stage1(first, last, phone10, email, addr, city, zipc):
    cdp('Emulation.setDeviceMetricsOverride', width=1440, height=900, deviceScaleFactor=1, mobile=False)
    dc_tab(); goto_url('https://app.drivecentric.com/#/workplan2/me'); time.sleep(5)
    if 'Best Contact Method' in js('document.body.innerText'):
        click_at_xy(1371,69); time.sleep(2)
        if 'Best Contact Method' in js('document.body.innerText'): return 'PANEL OPEN - ABORT'
    click_at_xy(997,30); time.sleep(3)
    for (x,y),v in [((497,212),first),((700,212),last),((903,212),phone10),((1106,212),email)]:
        click_at_xy(x,y); time.sleep(0.4); cdp('Input.insertText', text=v); time.sleep(0.6)
    time.sleep(5)
    vals=js("[...document.querySelectorAll('input')].filter(e=>e.offsetParent).map(e=>e.value)") or []
    if 'No matches' not in js('document.body.innerText'): return 'DUP/MATCH FOUND - not created'
    if email not in vals or first not in vals: return 'FIELDS WRONG %s'%vals
    click_at_xy(1254,212); time.sleep(5)
    if 'Customer Details' not in js('document.body.innerText'): return 'SCREEN2 MISSING'
    for (x,y),v in [((420,413),addr),((230,509),city),((608,509),zipc)]:
        click_at_xy(x,y); time.sleep(0.4); cdp('Input.insertText', text=v); time.sleep(0.5)
    click_at_xy(877,221); time.sleep(2); click_at_xy(800,364); time.sleep(2)
    click_at_xy(1160,221); time.sleep(2.5); click_at_xy(1088,330); time.sleep(3)
    t=js('document.body.innerText')
    return 'STAGE1 OK' if ('Campaign' in t and 'Acquisition' in t) else 'STAGE1 SOURCE NOT SET'

def nl_finish(first, last, phone10, phone_fmt, email, year, model, bps, mailer, area):
    cdp('Emulation.setDeviceMetricsOverride', width=1440, height=900, deviceScaleFactor=1, mobile=False)
    for _try in range(3):
        click_at_xy(945,331)
        for _ in range(10):
            time.sleep(0.8)
            if 'Add Custom Vehicle' in js('document.body.innerText'): break
        if 'Add Custom Vehicle' in js('document.body.innerText'): break
    if 'Add Custom Vehicle' not in js('document.body.innerText'):
        click_at_xy(1118,792); time.sleep(2)
        return 'VEHICLE PANE MISSING (form cancelled)'
    click_at_xy(530,167); time.sleep(1.2); click_at_xy(480,222); time.sleep(1.2)
    for (x,y),v in [((530,261),year),((719,261),'Volkswagen'),((908,261),model),((720,670),'Mastermind Acquire conquest, BPS %s; %s'%(bps,mailer))]:
        click_at_xy(x,y); time.sleep(0.5); cdp('Input.insertText', text=v); time.sleep(0.8)
    click_at_xy(944,798); time.sleep(2.5)
    t=js('document.body.innerText')
    if 'Campaign' not in t or 'Acquisition' not in t or model not in t:
        click_at_xy(1118,792); time.sleep(2)
        return 'SOURCE/VEHICLE NOT SET (form cancelled)'
    click_at_xy(1235,792); time.sleep(9)
    return nl_after(first, last, phone_fmt, email, year, model, bps, mailer, area)

def nl_after(first, last, phone_fmt, email, year, model, bps, mailer, area):
    # record can open on the Value tab: switch to Activity before verifying
    click_leaf('Activity'); time.sleep(5)
    s=js('document.body.innerText')
    if not ('New Customer' in s and last in s and 'Best Contact Method' in s): return 'NOT VERIFIED CREATE'
    o=nl_optin()
    r=dc_send_email('Your new %s options at the dealership'%model,[
     'Hi %s,'%first,'',
     "This is the salesperson at the dealership, just down the road from you in %s. You may have seen one of our recent mailers on the %s %s."%(area,year,model),'',
     "If a new vehicle is on your radar in the next few months, I'm happy to put together current numbers on a %s we actually have in stock, lease or finance, on whatever terms work for you. No pressure at all."%model,'',
     'Would a quick text or a visit this week be easier?','',
     'Best,'])
    chip=js("[...document.querySelectorAll('*')].filter(e=>e.children.length==0&&e.offsetParent&&e.textContent.trim()==%r).length"%email)
    if 'Total Price' in r['body'] or r['subj'].find(model)<0 or not chip: return 'COMPOSE PROBLEM optin=%s %s'%(o,r)
    click_at_xy(1159,853); time.sleep(8)
    t=js('document.body.innerText'); p=t.find('\nPAST\n'); seg=t[p:p+300]
    em='Email To Customer' in seg
    ch=('email' if em else '')+(' + opt-in text' if o=='PENDING' else '')
    if ch:
        logrow(first+' '+last, phone_fmt, 'mm-acquire (new lead created)', ch.strip(' +'),
          'NEW LEAD created (Campaign/Acquisition, %s %s): %s conquest, BPS %s, unassigned, %s; offered current in-stock numbers, no price quoted'%(year,model,area,bps,mailer))
    click_at_xy(1371,69); time.sleep(2)
    return 'DONE optin=%s email=%s'%(o,em)
