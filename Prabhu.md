# threads-ai-hacks-bot: काम के नियम

रोज़ एक AI hack Threads पर अपने आप डालने वाला bot। हर काम से पहले यह फ़ाइल पढ़ें। मालिक की बात सबसे ऊपर है।

## बनावट
- `hacks.json` में पहले से लिखे hacks, `generate.py` अगला hack चुनकर तस्वीर बनाता है, `publish.py` post करता है, `history.json` में हो चुकी posts।
- चलाने का समय `.github/workflows/daily.yml` में है।

## सावधानी
- दिन में एक ही post जाए। `history.json` हाथ से न बदलें।
- मालिक के कहे बिना असली post न चलाएँ; जाँच `dry_run` से करें।
- यह repo सबको दिखता है: token या कोई निजी जानकारी यहाँ न लिखें।
- `main` में merge मालिक की हाँ के बाद ही।

## नाम
- commit, branch और PR सिर्फ़ `Prabhu` नाम से हों, कोई और नाम, co-author लाइन या "generated with" न जोड़ें।
- पहले commit से पहले: `git config user.name "Prabhu"` और `git config user.email "343619738+mastermorn@users.noreply.github.com"`।
