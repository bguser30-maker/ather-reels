import json
w = json.load(open(r"C:\Users\MY PC\Documents\edits\ather-reels\atharva-intro\audio\vo_main.words.json", encoding="utf-8"))
print("words", len(w))
for x in w:
    print("%6.2f %5.2f  %s" % (x["t"], x["t"] + x["d"], x["word"]))
