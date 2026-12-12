
def outreach(name, first, phone_hint, src, hook, subject, body_paras, text_msg=None):
    import csv, datetime, re
    t=dc_open(name)
    if name.split()[-1] not in t[:400]: return 'NOT OPENED: '+t[:150].replace('\n','|')
    if 'Possible Duplicate' in t: return 'SKIP duplicate flag'
    if 'Sold' in t[:1500] and 'Delivered' in t[:1500]: pass
    p=t.find('\nPAST\n'); hist=t[p:p+1200]
    if re.search(r'• (Today|Yesterday)|\b[1-3]d\b|\b\d+h\b|\b\d+m\b', hist[:600]): return 'SKIP recent activity: '+hist[:400].replace('\n','|')
    s1=t.find('\nSales 1\n'); s1n=t[s1+9:s1+60].strip().split('\n')[0] if s1>=0 else '?'
    if s1>=0 and 'the salesperson' not in s1n: return 'SKIP Sales1='+s1n
    click_leaf('TEXT'); time.sleep(7)
    tt=js('document.body.innerText'); h=tt[:tt.find('PLANNED')] if 'PLANNED' in tt else tt
    flags=[k for k in ['OPT IN','RESEND','PENDING','landline','Opted out','DNC'] if k in h]
    txt='none'
    if not flags and text_msg:
        r=dc_send_text(text_msg); txt='text:'+r[:120]
    elif flags==['OPT IN']:
        click_leaf('OPT IN'); time.sleep(4); txt='opt-in sent'
    else: txt='flags'+str(flags)
    lines=['Hi %s,'%first,'']
    for para in body_paras: lines+= [para,'']
    lines+=['Best,']
    ci=t.find('\nContact\n'); cblk=t[ci:t.find('My Workplan',ci)] if ci>=0 else t[:600]
    if '@' not in cblk:
        # no email on file: email composer has no subject input -> log text/opt-in only
        if txt=='opt-in sent' or (txt.startswith('text:') and 'Text To Customer' in txt):
            now=datetime.datetime.now()
            ch='opt-in text' if txt=='opt-in sent' else 'text'
            with open('~/dealer-bot/outreach-log.csv','a',newline='') as f:
                csv.writer(f).writerow([now.strftime('%Y-%m-%d'),now.strftime('%H:%M'),name,phone_hint,src,ch+' (no email on file)',hook,RUN])
            return 'SENT '+ch+' (no email on file)'
        return 'NO EMAIL ON FILE, nothing sent '+txt[:80]
    r=dc_send_email(subject, lines)
    bad = (not r['body'].strip().startswith('Hi %s,'%first)) or 'Total Price' in r['body'] or r['subj']!=subject
    if bad:
        # composer often opens empty after an opt-in: reopen record and retry once
        t2=dc_open(name)
        if name.split()[-1] in t2[:400]:
            r=dc_send_email(subject, lines)
            bad = (not r['body'].strip().startswith('Hi %s,'%first)) or 'Total Price' in r['body'] or r['subj']!=subject
    if bad:
        if txt=='opt-in sent':
            now=datetime.datetime.now()
            with open('~/dealer-bot/outreach-log.csv','a',newline='') as f:
                csv.writer(f).writerow([now.strftime('%Y-%m-%d'),now.strftime('%H:%M'),name,phone_hint,src,'opt-in text',hook,RUN])
        return 'COMPOSE PROBLEM (NOT SENT) '+txt+' '+str(r)[:300]
    v=dc_click_send_verify()
    ok='Email To Customer' in v and 'Today' in v[:400]
    sent_text = txt.startswith('text:') and 'Text To Customer' in txt
    if not ok and not (txt=='opt-in sent' or sent_text): return 'NOT VERIFIED '+txt+' '+v
    ch=[]
    if sent_text: ch.append('text')
    if txt=='opt-in sent': ch.append('opt-in text')
    if ok: ch.append('email')
    ch=' + '.join(ch)
    now=datetime.datetime.now()
    with open('~/dealer-bot/outreach-log.csv','a',newline='') as f:
        csv.writer(f).writerow([now.strftime('%Y-%m-%d'),now.strftime('%H:%M'),name,phone_hint,src,ch,hook,RUN])
    return 'SENT '+ch+' | '+txt[:150]+' | '+v[:200]
