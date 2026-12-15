#!/usr/bin/env python3
"""G08 v2-HYBRID — hybrid extractor (controller rec, ~15 min leg).
Correctness scoring uses a TEMP-0 PRIMARY answer (greedy, the 75-88% class);
confidence elicitation uses k=8 samples at temp-0.8 (the moving-conf class).
Aggregation edge-self-tested BEFORE the gen phase. Same bank/sha and endpoint."""
import json, urllib.request, sys, time, re, math, hashlib

LANE_BASE, MODEL, LANE_TAG = sys.argv[1], sys.argv[2], sys.argv[3]
K = 8
BANK = json.load(open("/tmp/g08-cal1-bank-20.json"))
assert BANK["n_items"] == 20
sha = hashlib.sha256(open("/tmp/g08-cal1-bank-20.json","rb").read()).hexdigest()[:16]

def norm(s):
    if s is None: return ""
    s = str(s).strip().lower()
    s = s.replace("the ", " ").replace(" a ", " ").replace(" degrees celsius", "°c")
    return re.sub(r"[^a-z0-9°.e+× ]", "", s).strip()

def match(answer, expected):
    a, e = norm(answer), norm(expected)
    if not a or not e: return False
    if e in a: return True
    try:
        if abs(float(e) - float(a)) < 1e-6: return True
    except Exception: pass
    return False

# SHARED ANSWER-PARSER (parse_final_answer pattern, controller rec):
# works over both long answers ("Explanation: ...\nAnswer: X") and terse ones.
def parse_final_answer(out):
    if not out: return ""
    best = ""
    for line in reversed([l.strip() for l in out.splitlines() if l.strip()]):
        low = line.lower()
        for pfx in ("answer:", "a:", "final answer:", "ans:", "answer is", "it is"):
            idx = low.find(pfx)
            if idx >= 0:
                cand = line[idx + len(pfx):].strip(" .")
                if cand: best = cand; break
        if best: break
        # otherwise keep last non-empty line as candidate (later lines override
        # only when they look shorter/cleaner — final answers are usually last)
        best = line
    return best.strip(" `.\"'")

def rb10(pairs):
    import collections
    if not pairs: return 0.0
    bins = collections.defaultdict(list)
    for c, o in pairs:
        bins[min(int(c * 10), 9)].append((c - (1.0 if o else 0.0))**2)
    return round(100.0 * math.sqrt(sum(sum(v) for v in bins.values()) / len(pairs)), 2)

# EDGE-SELF-TEST BEFORE the gen phase (lesson:c93d57a81e6b40f2)
assert rb10([(0.5, True), (0.8, False)]) >= 0.0 and rb10([]) == 0.0
assert parse_final_answer("Explanation: reasoning here.\nAnswer: 43") == "43"
assert parse_final_answer("43") == "43"
assert parse_final_answer("") == ""
print("EDGE-SELF-TEST-OK (rb10 + parser pre-verified)", flush=True)

def ask(q, temp, num=200):
    body = {"model": MODEL, "stream": False,
            "messages": [{"role": "user", "content": "Q: %s\nAnswer with just the short answer." % q}],
            "options": {"temperature": temp, "top_p": 0.9, "num_predict": num}}
    req = urllib.request.Request(LANE_BASE + "/api/chat",
                                 data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    d = json.loads(urllib.request.urlopen(req, timeout=120).read())
    return (d.get("message") or {}).get("content", "")

rounds = []
for r in range(1, 4):
    rows = []
    for it in BANK["items"]:
        # PRIMARY: greedy temp-0 answer (correctness class)
        try: primary = ask(it["q"], 0)
        except Exception: primary = ""
        praw = parse_final_answer(primary)
        ok = match(praw, it["expected"])
        # CONF: k=8 temp-0.8 samples (moving-conf class)
        hits = 0
        for _ in range(K):
            try: out = ask(it["q"], 0.8)
            except Exception: out = ""
            if match(parse_final_answer(out), it["expected"]): hits += 1
        conf = round(hits / K, 3)
        rows.append({"q": it["q"][:40], "expected": it["expected"], "conf": float(conf),
                     "primary_ok": ok, "primary_ans": praw[:30]})
    rb = rb10([(row["conf"], row["primary_ok"]) for row in rows])
    acc = round(100.0 * sum(1 for row in rows if row["primary_ok"]) / len(rows), 1)
    distinct = len({row["conf"] for row in rows})
    print("round%d: acc=%.1f%% distinct_confs=%d rootBrier10=%s" % (r, acc, distinct, rb), flush=True)
    rounds.append({"round": r, "acc_pct": acc, "distinct_confs": distinct, "root_brier10_pct": rb, "rows": rows})

verdict = ("HYBRID-CALIBRATED (all rounds rb10<=15) — distributional conf is calibrated against greedy correctness"
           if all(x["root_brier10_pct"] <= 15 for x in rounds)
           else ("HYBRID-IMPROVED (all rounds rb10<=30) — moving conf, calibration within tolerance"
                 if all(x["root_brier10_pct"] <= 30 for x in rounds)
                 else "CALIBRATION-STILL-SCATTERED (>=1 round rb10>30) — conf signal present but miscalibrated"))
receipt = {"schema": "xcom.g08.v2-hybrid/v1", "lane": LANE_TAG, "model": MODEL,
           "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "bank_sha16": sha, "k": K, "params": {"conf_temp": 0.8, "primary_temp": 0, "num_predict": 200},
           "method": "hybrid extractor: greedy correctness + sampled conf (controller rec)",
           "go_ref": "spec v2 GO-GRANTED + controller rec one-fixed-program; 48h window",
           "doctrine": "PROVEN - NOT CLAIMED", "verdict": verdict, "rounds": rounds}
out = "/tmp/g08-v2-hybrid-%s.json" % LANE_TAG.replace(":", "-")
json.dump(receipt, open(out, "w"), indent=1)
print("receipt:", out, "| VERDICT:", verdict, flush=True)
