"""Step 1: pick the next AI hack from hacks.json, draw its image, save pending.json.
No paid API needed: the hacks are written in advance."""
import json, sys
from card import draw_card

history = json.load(open("history.json", encoding="utf-8"))
hacks = {h["n"]: h for h in json.load(open("hacks.json", encoding="utf-8"))}
n = history[-1]["n"] + 1

if n not in hacks:
    sys.exit(f"No hack #{n} in hacks.json. The list is finished: add more hacks and run again.")
left = len([k for k in hacks if k >= n])
if left <= 7:
    print(f"WARNING: only {left} hacks left in hacks.json. Add more soon.")

hack = dict(hacks[n])
img = f"images/hack-{n:02d}.png"
draw_card(n, hack["hook"], hack["label"], hack["prompt"], img)
hack["image"] = img
json.dump(hack, open("pending.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(f"Prepared hack #{n}: {hack['hook']}")
