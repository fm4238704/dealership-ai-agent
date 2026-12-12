import re, json, time
def mm_full(name):
    """Open Mastermind deal sheet for name; return (url, sheet text, notes text)."""
    mm_search(name)
    u, d = mm_open_first()
    click_at_xy(220, 547); time.sleep(4)
    t = js('document.body.innerText'); j = t.find('\nNotes\n')
    notes = t[j:j+1200] if j >= 0 else ''
    cdp('Input.dispatchKeyEvent', type='keyDown', key='Escape', code='Escape', windowsVirtualKeyCode=27)
    return u, d, notes

def dc_by_phone(q):
    """Open DriveCentric record by phone digits; return page text or 'NORES'."""
    dc_tab()
    goto_url('https://app.drivecentric.com/#/workplan2/me'); time.sleep(4)
    click_at_xy(1230, 30); time.sleep(1)
    js("document.activeElement.select && document.activeElement.select()")
    cdp('Input.insertText', text=q)
    s = ''
    for _ in range(15):
        time.sleep(1); s = js('document.body.innerText')
        if 'Primary Salesperson' in s or 'No results' in s: break
    if 'No results' in s: return 'NORES'
    click_at_xy(1187, 82)
    for _ in range(15):
        time.sleep(1); s = js('document.body.innerText')
        if '\nPAST\n' in s: break
    time.sleep(2)
    return js('document.body.innerText')

def dc_brief(s, n=2500):
    hi = s.find('\nActivity')
    hdr = s[max(0, hi-350):hi].replace('\n', ' | ')
    s1 = s.find('\nSales 1\n'); s1t = s[s1:s1+80].replace('\n', ' | ') if s1 >= 0 else ''
    p = s.find('\nPAST\n')
    return hdr + '\n' + s1t + '\n' + (s[p:p+n] if p >= 0 else '')

def full_scan(name, n=2500):
    u, d, notes = mm_full(name)
    ph = re.search(r'\((\d{3})\) (\d{3})-(\d{4})', d)
    out = {'name': name, 'url': u, 'sheet': d[:2400], 'notes': notes}
    if ph:
        s = dc_by_phone(''.join(ph.groups()))
        out['dc'] = 'NORES' if s == 'NORES' else dc_brief(s, n)
    return out
