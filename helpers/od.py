# Open Deals follow-up helpers (exec after all.py). send_email/send_text verify + log; brief() reads a record.
import re
def brief(n):
    t=dc_open(n)
    a=t.find('\nSalesperson\n'); b=t.find('My Workplan')
    hdr=t[a:b].replace('\n',' | ')
    p=t.find('\nPAST\n'); e=t.find('\nAdd\nVehicles',p)
    past=re.sub(r'\n{2,}','\n',t[p:e if e>0 else p+6000])
    past=re.sub(r'the salesperson\nSales & Leasing Consultant\nthe dealership\n(555) 555-0100\name@example.com','[sig]',past)
    return hdr[:450], past
def send_email(n,first,ph,subj,paras,hook,src='mining-open-deals'):
    t=dc_open(n)
    if n.split()[-1].lower() not in t[:400].lower(): return 'NOT OPENED'
    lines=['Hi %s,'%first,'']
    for p in paras: lines+=[p,'']
    lines+=['Best,']
    good=lambda r: r['body'].strip().startswith('Hi %s,'%first) and 'Total Price' not in r['body'] and r['subj']==subj
    r=dc_send_email(subj,lines)
    if not good(r):
        dc_open(n); r=dc_send_email(subj,lines)
        if not good(r): return 'COMPOSE PROBLEM '+str(r)[:200]
    v=dc_click_send_verify()
    ok='Email To Customer' in v and 'Today' in v
    if not ok:
        t2=dc_open(n); ok='Email To Customer • the salesperson • Today' in t2
    if ok: logrow(n,ph,src,'email',hook)
    return ok
def send_text(n,ph,msg,hook,src='mining-open-deals'):
    t=dc_open(n)
    if n.split()[-1].lower() not in t[:400].lower(): return 'NOT OPENED'
    r=dc_send_text(msg)
    ok='Text To Customer' in r and 'Today' in r
    if not ok:
        t2=dc_open(n); p=t2.find('\nPAST\n'); ok='Text To Customer • the salesperson • Today' in t2[p:p+400]
    if ok: logrow(n,ph,src,'text',hook)
    return ok, r[:120]
