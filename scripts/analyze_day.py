import json, urllib.request, time
url = f"https://samtwgt1-arch.github.io/costco-bf-2026/data/deals.json?cb={int(time.time())}"
d = json.loads(urllib.request.urlopen(url).read().decode())
day = d['days']['2026-12-03']
print('items:', len(day))
rows=[]
for it in day:
    orig = None
    for k in ('orig','original','list','list_price','original_price','price'):
        v = it.get(k)
        if isinstance(v,(int,float)) and v:
            orig = v; break
    sale = it.get('sale')
    if orig and sale and orig>sale:
        save=orig-sale
        pct=save/orig*100
        rows.append((pct,save,orig,sale,it.get('name',''),it.get('category',''),it.get('source','')))
rows.sort(key=lambda r:-r[0])
print('=== TOP by discount % ===')
for r in rows[:15]:
    print(f"{r[0]:.1f}% | NT${r[2]:,} -> NT${r[3]:,} save {r[1]:,.0f} | {r[4]} | {r[5]} | {r[6]}")
byamt=sorted(rows,key=lambda r:-r[1])
print('=== TOP by save amount ===')
for r in byamt[:15]:
    print(f"save NT${r[1]:,.0f} ({r[0]:.1f}%) | NT${r[2]:,} -> NT${r[3]:,} | {r[4]} | {r[5]} | {r[6]}")
hot=[r for r in rows if any(k in r[5]+r[4] for k in ('3C','電','手機','iPhone','iPad','MacBook','PS5','Switch','筆電'))]
print('=== 3C/家電 top ===')
for r in sorted(hot,key=lambda r:-r[1])[:10]:
    print(f"save NT${r[1]:,.0f} ({r[0]:.1f}%) | NT${r[2]:,} -> NT${r[3]:,} | {r[4]} | {r[5]}")
jew=[r for r in rows if any(k in r[5]+r[4] for k in ('金','鑽','珠','首飾','項','戒','腕錶','錶'))]
print('=== 珠寶/時計 top ===')
for r in sorted(jew,key=lambda r:-r[1])[:8]:
    print(f"save NT${r[1]:,.0f} ({r[0]:.1f}%) | NT${r[2]:,} -> NT${r[3]:,} | {r[4]} | {r[5]}")
