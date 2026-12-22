"""Step 2: post pending.json to Threads with its image, then log it in history.json."""
import json, os, time, requests
from already_posted import today_ist

API = "https://graph.threads.com/v1.0"
token, uid = os.environ["THREADS_TOKEN"], os.environ["THREADS_USER_ID"]
repo, branch = os.environ["GITHUB_REPOSITORY"], os.environ.get("BRANCH", "main")
hack = json.load(open("pending.json", encoding="utf-8"))
image_url = f"https://raw.githubusercontent.com/{repo}/{branch}/{hack['image']}"

if os.environ.get("DRY_RUN") == "true":
    ok = requests.get(f"{API}/me", params={"fields": "id", "access_token": token}).status_code
    print("Threads token works" if ok == 200 else f"PROBLEM: Threads token refused (HTTP {ok})")
    print("DRY RUN, not posting:\n", hack["post"], "\n", image_url); raise SystemExit

r = requests.post(f"{API}/{uid}/threads", data={
    "media_type": "IMAGE", "image_url": image_url, "text": hack["post"],
    "topic_tag": hack["tag"], "is_made_with_ai": "true", "access_token": token})
r.raise_for_status()
time.sleep(35)  # Threads asks you to wait ~30s before publishing
r = requests.post(f"{API}/{uid}/threads_publish",
                  data={"creation_id": r.json()["id"], "access_token": token})
r.raise_for_status()
print("Published:", r.json()["id"])

history = json.load(open("history.json", encoding="utf-8"))
history.append({"n": hack["n"], "hook": hack["hook"], "prompt": hack["prompt"], "date": today_ist()})
json.dump(history, open("history.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
os.remove("pending.json")
