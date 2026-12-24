import argparse
import hashlib
import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent
WEIGHTS = [20, 25, 20, 15, 10, 10]

def read(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))

def write(p, obj):
    with Path(p).open("x", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)

def digest(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def prepare(out, repeats, seed):
    dataset = ROOT / "datasets/real-world.json"
    skill = ROOT.parent / "SKILL.md"
    cases = read(dataset)
    if repeats < 1 or len({c["id"] for c in cases}) != len(cases):
        raise ValueError("invalid repeats or duplicate cases")
    out.mkdir(parents=True, exist_ok=False)
    rng = random.Random(seed)
    jobs, key = [], {}
    for c in cases:
        for rep in range(repeats):
            for arm in ("A", "B"):
                uid = f"{rng.getrandbits(128):032x}"
                key[uid] = dict(case=c["id"], repeat=rep, arm=arm)
                jobs.append(dict(id=uid, prompt="\n".join(filter(None, [c.get("context"), c["prompt"]])), skill=skill.read_text(encoding="utf-8") if arm=="B" else ""))
    rng.shuffle(jobs)
    write(out/"jobs.json", jobs)
    write(out/"private-key.json", key)
    write(out/"manifest.json", dict(seed=seed, repeats=repeats, dataset_sha256=digest(dataset), skill_sha256=digest(skill)))

def indexed(rows, field):
    result = {}
    for row in rows:
        uid = row["id"]
        if uid in result or field not in row:
            raise ValueError("duplicate ID or missing field")
        result[uid] = row[field]
    return result

def blind(out, responses):
    key = read(out/"private-key.json")
    manifest = read(out/"manifest.json")
    dataset = ROOT/"datasets/real-world.json"
    if digest(dataset) != manifest["dataset_sha256"]:
        raise ValueError("dataset changed")
    cases = {c["id"]:c for c in read(dataset)}
    answers = indexed(read(responses), "answer")
    if set(answers)!=set(key) or not all(isinstance(a,str) and a.strip() for a in answers.values()):
        raise ValueError("missing, extra or empty answers")
    rows = []
    for uid, answer in answers.items():
        c = cases[key[uid]["case"]]
        rows.append(dict(id=uid, context=c.get("context",""), prompt=c["prompt"], criterion=c["criterion"], answer=answer))
    random.Random(manifest["seed"]+1).shuffle(rows)
    write(out/"blind.json", rows)

def report(out, scores):
    key = read(out/"private-key.json")
    ratings = indexed(read(scores), "scores")
    if set(ratings)!=set(key):
        raise ValueError("missing or extra ratings")
    pairs, masks = {}, {}
    for uid, values in ratings.items():
        if not isinstance(values, list) or len(values)!=6 or any(v is not None and (type(v) is not int or v not in (0,1,2)) for v in values):
            raise ValueError("six ratings in {0,1,2,null} required")
        mask = tuple(v is not None for v in values)
        weight = sum(w for w,m in zip(WEIGHTS,mask) if m)
        if not weight:
            raise ValueError("all dimensions are N/A")
        k=key[uid]
        pair=(k["case"],k["repeat"])
        if pair in masks and masks[pair]!=mask:
            raise ValueError("paired N/A masks differ")
        masks[pair]=mask
        pairs.setdefault(pair,{})[k["arm"]]=100*sum(v*w/2 for v,w in zip(values,WEIGHTS) if v is not None)/weight
    n=len(pairs)
    if not n or any(set(p)!={"A","B"} for p in pairs.values()):
        raise ValueError("incomplete pairs")
    result=dict(pairs=n, A=sum(p["A"] for p in pairs.values())/n, B=sum(p["B"] for p in pairs.values())/n, delta=sum(p["B"]-p["A"] for p in pairs.values())/n, wins=sum(p["B"]>p["A"] for p in pairs.values()), ties=sum(p["B"]==p["A"] for p in pairs.values()), losses=sum(p["B"]<p["A"] for p in pairs.values()))
    write(out/"report.json",result)
    print(json.dumps(result))

def main():
    p=argparse.ArgumentParser()
    p.add_argument("action",choices=["prepare","blind","report"])
    p.add_argument("out",type=Path)
    p.add_argument("--input",type=Path)
    p.add_argument("--repeats",type=int,default=3)
    p.add_argument("--seed",type=int,default=42)
    a=p.parse_args()
    if a.action=="prepare": prepare(a.out,a.repeats,a.seed)
    elif not a.input: p.error("--input required")
    elif a.action=="blind": blind(a.out,a.input)
    else: report(a.out,a.input)

if __name__=="__main__": main()
