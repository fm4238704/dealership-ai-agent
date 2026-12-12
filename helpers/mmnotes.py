import csv, os, datetime
DONE='~/dealer-bot/mm-notes-done.csv'
def mm_done_set():
    if not os.path.exists(DONE): return set()
    return set(r[1] for r in csv.reader(open(DONE)) if len(r)>1)
def mm_done_add(name, result):
    with open(DONE,'a',newline='') as f:
        csv.writer(f).writerow([datetime.date.today().isoformat(), name, result])
def mm_note_for(name, note, mmdate='12/07'):
    """Open deal sheet; if name matches and no note for mmdate, add note. Returns status str."""
    mm_tab()
    goto_url('https://dealer.automotivemastermind.com/command-center'); time.sleep(5)
    t = mm_search(name)
    if 'No results' in t: return 'NO SHEET'
    u, d = mm_open_first()
    last = name.split()[-1].lower()
    if last not in d[:400].lower(): return 'MISMATCH: '+d[:120].replace('\n',' | ')
    click_at_xy(220,547); time.sleep(3)
    t = js('document.body.innerText'); j = t.find('\nNotes\n')
    notes = t[j:j+600] if j>=0 else ''
    if '\n'+mmdate+' ' in notes or '\n'+mmdate+' -' in notes: return 'ALREADY'
    click_at_xy(534,247); time.sleep(0.5)
    cdp('Input.insertText', text=note); time.sleep(0.5)
    click_at_xy(726,234); time.sleep(4)
    t = js('document.body.innerText'); j = t.find('\nNotes\n')
    ok = note[:40] in t[j:j+900]
    return 'ADDED' if ok else 'NOT CONFIRMED'
