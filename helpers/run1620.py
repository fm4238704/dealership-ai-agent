exec(open('~/dealer-bot/helpers/all.py').read())
exec(open('~/dealer-bot/helpers/outreach.py').read())
RUN='cron-16:20'
import json, os
HOOK='new point of contact (old rep left); trade value/payoff/upgrade, month-end'
SUBJ=['Your new contact at the dealership','Checking in from the dealership','Quick hello from the dealership']
BODIES=[
 ["I'm the salesperson at the dealership. The person you worked with here before has moved on, so I'll be your point of contact going forward.",
  "If it would help, I can pull your current trade value, payoff, or what an upgrade would look like. Today is the last day of the month, which is usually when there's the most room on deals, so it's a good time to see the numbers. No pressure either way.",
  "Is it easier to reach you by text or email?"],
 ["My name is the salesperson, and I'm with the dealership. Your previous contact here is no longer with us, so I wanted to introduce myself as your go-to person.",
  "Whenever you're curious, I'm happy to look up what your car is worth, your payoff, or upgrade options. Month-end is usually when we have the most flexibility, and I can run numbers before it closes. Totally your call.",
  "Just reply here if anything comes up."],
 ["This is the salesperson from the dealership. The salesperson you dealt with before has left, and I'm now your point of contact here.",
  "If you're thinking about your next car at all, I can put together your trade value, payoff, or a few upgrade options. We're at month-end, which tends to be the best time for room on a deal. No obligation.",
  "Happy to help whenever it's useful."],
]
TEXT="Hi {f}, this is the salesperson at the dealership. I'm your new point of contact since your previous rep left. If you'd like, I can pull your trade value, payoff or upgrade options before month-end closes. No pressure!"
def run_batch(names, tag, start=0):
    out=[]
    for i,n in enumerate(names):
        f=n.split()[0]
        k=(start+i)%3
        try:
            r=outreach(n,f,'','mining-orphans',HOOK,SUBJ[k],BODIES[k],text_msg=TEXT.format(f=f))
        except Exception as e:
            r='ERROR '+str(e)[:200]
        out.append([n,r[:300]])
        json.dump(out,open('~/dealer-bot/run-1620-%s.json'%tag,'w'))
        print(n,'=>',r[:200])
    goto_url('https://app.drivecentric.com/#/workplan2/me')
    return out
