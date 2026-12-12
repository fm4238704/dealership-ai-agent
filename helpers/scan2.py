
def scan_dc(name, out='~/dealer-bot/scan-1420-1207.json'):
    import json, os
    t=dc_open(name)
    rec={'name':name,'opened': name.split()[-1].lower() in t[:400].lower()}
    rec['dup']='Possible Duplicate' in t
    rec['head']=t[:900]
    p=t.find('\nPAST\n'); rec['past']=t[p:p+3500] if p>=0 else ''
    ci=t.find('\nContact\n'); rec['contact']=t[ci:ci+250] if ci>=0 else ''
    for k in ['Sales 1','Sales 2']:
        i=t.find('\n'+k+'\n'); rec[k]=t[i+len(k)+2:i+len(k)+40].split('\n')[0] if i>=0 else ''
    if rec['opened']:
        click_leaf('TEXT'); time.sleep(7)
        tt=js('document.body.innerText'); h=tt[:tt.find('PLANNED')] if 'PLANNED' in tt else tt
        rec['textflags']=[k for k in ['OPT IN','RESEND','PENDING','landline','Opted out','DNC'] if k in h]
        i=h.find('PENDING'); rec['pending']=h[i:i+40] if i>=0 else ''
        rec['textarea']=js("[...document.querySelectorAll('textarea')].filter(e=>e.offsetParent).length")
    d=json.load(open(out)) if os.path.exists(out) else {}
    d[name]=rec; json.dump(d,open(out,'w'),indent=1)
    return rec
