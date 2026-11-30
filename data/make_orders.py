import random,sys
seed,topics=int(sys.argv[1]),sys.argv[2].split(',')
R=random.Random(seed)
J=["look_up","count","repeats","missing","days","area","distance","add","compare","divide"]
T=["about to print it","a colleague told them","about to tell the boss","about to sign","thinks one thing caused another",
   "wants to use an old number for this year","plans to stop doing something because of it","saw it in a message","assumes the list is complete","wants to rank someone as best because of it"]
S=["very short","very short, no punctuation","long, wanders before asking","normal","normal","in a hurry, one spelling mistake","polite","asked as yes/no","two sentences"]
rows=[];bag=[];
def pick(k,no=()):
    global bag
    out=[]
    while len(out)<k:
        if not bag: bag=J[:];R.shuffle(bag)
        j=bag.pop()
        if j in out: continue
        out.append(j)
    return out
for k,t in [(1,0)]*7+[(0,1)]*5+[(2,0)]*8+[(1,1)]*5+[(3,0)]*3+[(2,1)]*2:
    js=pick(k); 
    if t: js.append("CLAIM")
    rows.append(js)
R.shuffle(rows);ts=T*3;R.shuffle(ts)
for i,js in enumerate(rows,1):
    s=R.choice(S) if "CLAIM" not in js else R.choice([x for x in S if x!="asked as yes/no"])
    if len(js)>1 and s.startswith("very short"): s="normal"
    if len(js)>1 and s=="asked as yes/no": s="normal"
    if s=="asked as yes/no" and js[0] not in ("repeats","missing"): s="normal"
    print(f"{i} | {' + '.join(js)}{' ('+ts.pop()+')' if 'CLAIM' in js else ''} | {R.choice(topics)} | {s}")
