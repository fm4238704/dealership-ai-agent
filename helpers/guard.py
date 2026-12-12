# Guarded clicks for the DriveCentric Add Customer form.
# Why: DriveCentric sometimes closes the form or restores another customer's panel,
# and coordinate clicks then land on that customer's record (Credit App, composer).
# Rule: never click a form coordinate unless the form is confirmed on screen first.
# Load with: exec(open('~/dealer-bot/helpers/guard.py').read())

def form_state(last=None, zip_code=None):
    """Return 'screen1', 'screen2' or 'gone'. Checks visible inputs by placeholder (+ values if given)."""
    import json
    r = js('''(()=>{const v=[...document.querySelectorAll('input[placeholder]')].filter(i=>i.offsetParent);
      const g=p=>{const e=v.find(i=>i.placeholder.toLowerCase()==p); return e?e.value:null};
      return JSON.stringify({last:g('last name'), zip:g('zip code'), addr:g('address')})})()''')
    s = json.loads(r)
    if s['zip'] is not None or s['addr'] is not None:
        if zip_code and (s['zip'] or '') != zip_code:
            return 'gone'
        return 'screen2'
    if s['last'] is not None:
        if last and last.lower() not in (s['last'] or '').lower():
            return 'gone'
        return 'screen1'
    return 'gone'

def safe_click(x, y, expect, last=None, zip_code=None, wait=1.5):
    """Click (x,y) only if the form is on the expected screen. Returns True if clicked.
    expect: 'screen1' or 'screen2'. On False: do NOT keep clicking. Close any open panel
    (X 1371,69; Credit App X 1296,69 then 'Yes' discard), go back to the workplan, start the customer over."""
    import time
    st = form_state(last, zip_code)
    if st != expect:
        print(f'GUARD STOP: form is {st}, expected {expect}. No click at ({x},{y}).')
        return False
    click_at_xy(x, y)
    time.sleep(wait)
    return True

def run_lock(action, job='run'):
    """action 'check' -> True if another run holds a fresh lock (<35 min). 'take' / 'release'."""
    import os, time
    p = '~/dealer-bot/run.lock'
    if action == 'check':
        return os.path.exists(p) and time.time() - os.path.getmtime(p) < 35 * 60
    if action == 'take':
        open(p, 'w').write(f'{job} {time.strftime("%Y-%m-%d %H:%M")}\n')
    if action == 'release' and os.path.exists(p):
        os.remove(p)
