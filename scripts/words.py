import json,sys
for b in sys.argv[1:]:
    ws=[]
    for sg in json.load(open(f"tx/{b}.json")):
        for t,z in sg:
            if t.startswith(" ") or not ws: ws.append([t.strip(),z])
            else: ws[-1][0]+=t
    print("##",b); print(" ".join(f"{w}@{z:.1f}" for w,z in ws))
