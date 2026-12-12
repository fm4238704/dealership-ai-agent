RUN='cron-15:20'
import time, json
def dc_tab():
    tabs = list_tabs()
    d=[t for t in tabs if 'drivecentric' in t['url']][0]
    switch_tab(d['targetId'])
    cdp('Emulation.setDeviceMetricsOverride', width=1440, height=900, deviceScaleFactor=1, mobile=False)
def mm_tab():
    tabs = list_tabs()
    d=[t for t in tabs if 'automotivemastermind' in t['url']][0]
    switch_tab(d['targetId'])
    cdp('Emulation.setDeviceMetricsOverride', width=1440, height=900, deviceScaleFactor=1, mobile=False)
def dc_open(name):
    goto_url('https://app.drivecentric.com/#/workplan2/me'); time.sleep(4)
    click_at_xy(1230,30); time.sleep(1)
    js("document.activeElement.select && document.activeElement.select()")
    cdp('Input.insertText', text=name)
    for _ in range(20):
        time.sleep(1)
        s=js('document.body.innerText')
        if 'Primary Salesperson' in s or 'No results' in s or 'Salesperson\n' in s: break
    time.sleep(1)
    click_at_xy(1187,82)
    for _ in range(15):
        time.sleep(1)
        s=js('document.body.innerText')
        if '\nPAST\n' in s and name.split()[-1].lower() in s[:400].lower(): break
    time.sleep(2)
    return js('document.body.innerText')
def dc_summary(t, n=2500):
    out=[]
    for k in ['Sales 1','Sales 2','Open Deal','Best Contact Method']:
        i=t.find('\n'+k+'\n')
        if i>=0: out.append(t[i:i+60].replace('\n',' | '))
    p=t.find('\nPAST\n')
    up=t.find('\nUPCOMING') 
    return '\n'.join(out)+'\n--PAST--\n'+(t[p:p+n] if p>=0 else t[:n])
def click_leaf(text):
    return js("""(() => {const els=[...document.querySelectorAll('*')].filter(e=>e.children.length==0 && e.innerText && e.innerText.trim()==%s && e.offsetParent);
    if(!els.length) return 'none'; const r=els[0].getBoundingClientRect(); els[0].click(); return [r.x,r.y,els.length];})()""" % json.dumps(text))

def mm_search(name):
    mm_tab()
    if 'command-center' not in js('location.href') and 'dealsheet' not in js('location.href'):
        goto_url('https://dealer.automotivemastermind.com/command-center'); time.sleep(6)
    click_at_xy(633,30); time.sleep(1)
    click_at_xy(493,30); time.sleep(0.5)
    js("document.activeElement.select && document.activeElement.select()")
    cdp('Input.insertText', text=name); time.sleep(5)
    t=js('document.body.innerText')
    return t
def mm_open_first():
    click_at_xy(450,75); time.sleep(8)
    t=js('document.body.innerText'); i=t.find('\nBack\n')
    return js('location.href'), (t[i:i+3500] if i>=0 else t[:3500])

def mm_note(text):
    click_at_xy(220,547); time.sleep(3)
    click_at_xy(534,247); time.sleep(0.5)
    cdp('Input.insertText', text=text); time.sleep(0.5)
    click_at_xy(726,234); time.sleep(3)
    t=js('document.body.innerText')
    return ('successfully' in t) or (text[:30] in t)

def dc_send_text(msg):
    click_leaf('TEXT'); time.sleep(7)
    t=js('document.body.innerText')
    head=t[:t.find('PLANNED')] if 'PLANNED' in t else t
    for k in ['OPT IN','RESEND','PENDING','Opted out','landline']:
        if k in head: return 'BLOCKED:'+k
    n=js("document.querySelectorAll('textarea').length")
    if not n: return 'NO TEXTAREA'
    js("(()=>{const t=[...document.querySelectorAll('textarea')].find(e=>e.offsetParent); t.focus(); t.select();})()")
    cdp('Input.insertText', text=msg); time.sleep(1)
    v=js("[...document.querySelectorAll('textarea')].find(e=>e.offsetParent).value")
    if v!=msg: return 'MISMATCH:'+str(v)[:200]
    r=click_leaf('SEND'); time.sleep(6)
    t=js('document.body.innerText'); p=t.find('\nPAST\n')
    return 'SENT? '+str(r)+' :: '+t[p:p+300].replace('\n',' | ')

def dc_send_email(subject, lines):
    click_leaf('EMAIL'); time.sleep(7)
    to=js("(()=>{const s=document.body.innerText; const i=s.indexOf('To'); return s.slice(i,i+120)})()")
    js("(()=>{const s=document.querySelector('input.subject'); s.focus(); s.select();})()")
    cdp('Input.insertText', text=subject); time.sleep(0.5)
    js("(()=>{const d=document.querySelector('iframe.tox-edit-area__iframe').contentDocument; d.body.innerHTML='<p><br></p>';})()")
    r=js("(()=>{const f=document.querySelector('iframe.tox-edit-area__iframe'); const b=f.getBoundingClientRect(); return [b.x,b.y,b.width,b.height]})()")
    click_at_xy(r[0]+100, r[1]+20); time.sleep(0.5)
    for i,l in enumerate(lines):
        if l: cdp('Input.insertText', text=l)
        if i<len(lines)-1:
            cdp('Input.dispatchKeyEvent', type='keyDown', key='Enter', code='Enter', windowsVirtualKeyCode=13, text='\r')
            cdp('Input.dispatchKeyEvent', type='keyUp', key='Enter', code='Enter', windowsVirtualKeyCode=13)
    time.sleep(1)
    body=js("document.querySelector('iframe.tox-edit-area__iframe').contentDocument.body.innerText")
    subj=js("document.querySelector('input.subject').value")
    return {'subj':subj,'body':body,'to':to}

def dc_click_send_verify(kind='Email To Customer'):
    r=click_leaf('SEND'); time.sleep(7)
    t=js('document.body.innerText'); p=t.find('\nPAST\n')
    return str(r)+' :: '+t[p:p+300].replace('\n',' | ')

SIG=['Best,']
def logrow(cust, phone, src, ch, hook):
    import csv, datetime
    now=datetime.datetime.now()
    with open('~/dealer-bot/outreach-log.csv','a',newline='') as f:
        csv.writer(f).writerow([now.strftime('%Y-%m-%d'), now.strftime('%H:%M'), cust, phone, src, ch, hook, RUN])

