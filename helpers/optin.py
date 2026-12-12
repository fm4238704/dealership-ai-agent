
def optin(name, phone_log, src, hook, want_phone=None):
    t=dc_open(name)
    if name.split()[-1].lower() not in t[:400].lower(): return 'NOT OPENED'
    if 'Possible Duplicate' in t: return 'SKIP dup'
    p=t.find('\nPAST\n')
    if '• Today' in t[p:p+700] or '• Yesterday' in t[p:p+700]: return 'SKIP recent: '+t[p:p+300].replace('\n','|')
    click_leaf('TEXT'); time.sleep(8)
    tt=js('document.body.innerText'); i=tt.find('PLANNED'); h=tt[max(0,i-250):i]
    if 'PENDING' in h or 'RESEND' in h or 'Opted out' in h or 'DNC' in h or 'landline' in h: return 'SKIP flags: '+h.replace('\n','|')[-150:]
    if want_phone and want_phone not in h: return 'PHONE MISMATCH: '+h.replace('\n','|')[-150:]
    r=js("""(()=>{const e=[...document.querySelectorAll('*')].filter(e=>e.children.length==0&&e.innerText&&e.innerText.trim()=='OPT IN'&&e.offsetParent)[0]; if(!e) return null; const b=(e.closest('button')||e).getBoundingClientRect(); return [b.x+b.width/2,b.y+b.height/2];})()""")
    if not r: return 'NO OPT IN BUTTON'
    click_at_xy(r[0], r[1])
    for _ in range(10):
        time.sleep(2)
        tt=js('document.body.innerText'); i=tt.find('PLANNED'); h=tt[max(0,i-250):i]
        if 'PENDING' in h: break
    pp=tt.find('\nPAST\n'); top=tt[pp:pp+700]
    if 'PENDING' in h and 'Today' in top and 'opted out' not in top.lower():
        logrow(name, phone_log, src, 'opt-in text', hook); return 'SENT opt-in'
    return 'UNVERIFIED: '+h.replace('\n','|')[-120:]+' || '+top[:250].replace('\n','|')
