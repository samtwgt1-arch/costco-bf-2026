#!/usr/bin/env python3
"""Fetch Costco TW Black Friday 2026 daily lists from daybuy.tw (non-official mirror of Costco FB posts),
merge into site data, regenerate site/. Run from repo root: python3 scripts/build_site.py"""
import re, json, html as H, subprocess, sys, os, datetime

DAYS = {  # date -> daybuy post id (DAY1..DAY6 published so far; discovery adds the rest)
    "2026-11-23": None, "2026-11-24": None, "2026-11-25": None,
    "2026-11-26": None, "2026-11-27": None, "2026-11-28": None,
    "2026-11-29": None, "2026-11-30": None, "2026-12-01": None,
    "2026-12-02": None, "2026-12-03": None, "2026-12-04": None,
    "2026-12-05": None, "2026-12-06": None,
}
已知ID = {"2026-11-23": 281746, "2026-11-24": 282315, "2026-11-25": 282907,
          "2026-11-26": 283386, "2026-11-27": 283765, "2026-11-28": 284043,
          "2026-11-29": 284362, "2026-12-03": 286177}

def load_id_cache():
    """持久化的 post id 快取：discover 偶爾限流失敗時，已發現的日期不能從站上消失"""
    p = "scripts/known_ids.json"
    try:
        return json.load(open(p, encoding="utf-8"))
    except Exception:
        return {}

def save_id_cache(cache):
    json.dump(cache, open("scripts/known_ids.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

CATS = [
    ("3C家電", r"顯示器|電視|笔记型|筆電|筆記型|電競|螢幕|滑鼠|鍵盤|耳機|喇叭|劇院|路由|攝影機|NVR|手機殼|充電|延長線|旅充|NB|Mac|Switch|iPad|IPAD|iPhone|IPHONE|WATCH|Watch|平板"),
    ("大家電", r"冰箱|洗衣|洗脫烘|洗碗機|乾衣|衣櫥|除濕|冷氣|冷氣|冷凍柜"),
    ("廚房家電", r"氣炸|咖啡機|微波|烤箱|料理電磁爐|食物處理機|果汁機|奶泡|溫控壺|熱水杯|電鍋|烤麵包"),
    ("清潔家务", r"吸塵器|洗地機|掃地|清淨|除蟎|掛燙|織物清潔|滅火"),
    ("五金工具", r"電鑽|工具|清洗機|馬達|桌|椅|推車|折疊桌|燈|手電筒|暖暖包|地墊|安全鎖|馬桶|毛巾架"),
    ("服飾鞋帽", r"外套|毛衣|內衣|內褲|牛仔褲|長褲|上衣|襪|鞋|帽|羽絨|背心|褲襪|睡衣|睡衣兩件"),
    ("家居寢飾", r"被|床墊|床包|毯|枕|地毯|窗簾|浴簾|毛巾|蠟燭|擺飾|裝飾|聖誕|耶誕|娃娃|玩具|拼圖|樂高|積木"),
    ("食品飲料", r"雞|豬|牛|羊|蟹|魚|蝦|餃|飯|麵|麵包|餅|糖|巧克力|冰淇淋|雪糕|燕麥|堅果|果|茶|咖啡|酒|啤酒|礦泉水|椰子水|氣泡|酸奶|乳|罐|泡澡|零食|薯|瓜|糕|捲|排|排輪"),
    ("美妝保養", r"精華|面霜|保濕|化妝水|面膜|洗髮|護髮|沐浴|牙膏|漱口水|牙刷|刮鬍|衛生棉|棉條|安心褲|膠囊|鈣片|維生素|益生菌|蛋白|潔膚|修護|精華露|精油|擴香"),
    ("珠宝金飾", r"鑽石|克拉|珍珠|黄金|黃金|金條|K金|項鍊|手鍊|耳環|戒指"),
    ("汽車機車", r"機油|胎壓|鍍膜|車香|消臭|手機架|安全帽|貼膜|滑板車"),
    ("旅遊其他", r"住宿券|溫泉|行李箱|旅行|托特包|後背包|頸枕|寵物|貓|狗"),
]

def cat_of(name):
    for c, pat in CATS:
        if re.search(pat, name):
            return c
    return "其他"

def fmt(d):  return d.replace("-", "")

def parse_page(h):
    rows, seen = [], set()
    priced_urls = set()
    # 依出現順序掃描：商品連結前最近的商品圖附給它
    events = []
    for m in re.finditer(r'<img[^>]*src="(https://static\.daybuy\.tw/[^"]+\.(?:jpe?g|png))"', h):
        if '封面' in m.group(1):
            continue
        events.append((m.start(), 'img', m.group(1), None))
    for m in re.finditer(r'<a href="(https://www\.daybuy\.tw/costco/\d+/)">([^<]{4,150}?)</a>(?:<br\s*/?>\s*\n?\s*(原價:[^<]*</p>))?', h):
        events.append((m.start(), 'item', m.group(1), (m.group(2), m.group(3))))
    events.sort()
    last_img = None
    for pos, kind, val, extra in events:
        if kind == 'img':
            last_img = val
            continue
        url, (raw_name, priceblk) = val, extra
        name = H.unescape(raw_name).strip()
        if not re.search(r'#\d+', name):
            continue
        if url in priced_urls and priceblk is None:
            continue
        pm = re.search(r'原價:\s*([\d,]+)元\s*折價:\s*([\d,]+)元\s*特價:\s*([\d,]+)元', priceblk or '')
        g = lambda s: int(s.replace(',', ''))
        num = re.search(r'#(\d+)', name)
        clean = re.sub(r'\s+#\d+.*$', '', name)
        if pm:
            orig, off, sale = g(pm.group(1)), g(pm.group(2)), g(pm.group(3))
            priced_urls.add(url)
            rows.append({"name": clean, "item_no": num.group(1),
                         "orig": orig, "off": off, "sale": sale,
                         "pct": round(off / orig * 100, 1), "cat": cat_of(clean),
                         "url": url, "img": last_img})
        elif url not in priced_urls:
            rows.append({"name": clean, "item_no": num.group(1),
                         "orig": None, "off": None, "sale": None, "pct": None,
                         "cat": cat_of(clean), "url": url, "img": last_img})
    ded = []
    for r in rows:
        k = (r["item_no"] or r["name"])
        if k in seen:
            continue
        seen.add(k)
        ded.append(r)
    return ded

def discover(date):
    """find daybuy post id for a date via its sale listing page"""
    try:
        h = subprocess.run(["curl", "-s", "-m", "40", "-A", "Mozilla/5.0",
                            "https://www.daybuy.tw/costco/hypermarket-news/hypermarket-sale/"],
                           capture_output=True, text=True).stdout
        # daybuy 標題日期不補零（12/1 非 12/01），兩種格式都要匹配
        ds = str(int(date[5:7])) + "/" + str(int(date[8:]))
        mm = re.search(r'href="https://www\.daybuy\.tw/costco/(\d+)/"[^>]*>Costco好市多 2026黑色購物節' + ds + r' DAY\d+\(優惠目擊情報\)', h)
        if mm:
            return int(mm.group(1))
        # 尚未出「目擊情報」時，退回當天 16:00 公布的「預告中」貼文（＝明日清單）
        mm = re.search(r'href="https://www\.daybuy\.tw/costco/(\d+)/"[^>]*>Costco好市多 2026黑色購物節' + ds + r' DAY\d+\(優惠預告中\)', h)
        if mm:
            return int(mm.group(1))
        # 預告貼文可能只出現在 /costco/ 首頁列表（尚未進 hypermarket-sale 分頁）
        h2 = subprocess.run(["curl", "-s", "-m", "40", "-A", "Mozilla/5.0",
                             "https://www.daybuy.tw/costco/"],
                            capture_output=True, text=True).stdout
        mm = re.search(r'href="https://www\.daybuy\.tw/costco/(\d+)/"[^>]*>Costco好市多 2026黑色購物節' + ds + r' DAY\d+\(優惠預告中\)', h2)
        return int(mm.group(1)) if mm else None
    except Exception:
        return None

def discover2(date):
    """回傳 (目擊情報id, 預告中id)；預告貼文是前一日 16:00 公告的明日清單"""
    ds = str(int(date[5:7])) + "/" + str(int(date[8:]))
    h = subprocess.run(["curl", "-s", "-m", "40", "-A", "Mozilla/5.0",
                        "https://www.daybuy.tw/costco/hypermarket-news/hypermarket-sale/"],
                       capture_output=True, text=True).stdout
    hit = re.search(r'href="https://www\.daybuy\.tw/costco/(\d+)/"[^>]*>Costco好市多 2026黑色購物節' + ds + r' DAY\d+\(優惠目擊情報\)', h)
    mid = int(hit.group(1)) if hit else None
    hit = re.search(r'href="https://www\.daybuy\.tw/costco/(\d+)/"[^>]*>Costco好市多 2026黑色購物節' + ds + r' DAY\d+\(優惠預告中\)', h)
    tid = int(hit.group(1)) if hit else None
    if tid is None:
        h2 = subprocess.run(["curl", "-s", "-m", "40", "-A", "Mozilla/5.0",
                             "https://www.daybuy.tw/costco/"],
                            capture_output=True, text=True).stdout
        hit = re.search(r'href="https://www\.daybuy\.tw/costco/(\d+)/"[^>]*>Costco好市多 2026黑色購物節' + ds + r' DAY\d+\(優惠預告中\)', h2)
        tid = int(hit.group(1)) if hit else None
    return mid, tid

def fetch_rows(pid):
    h = subprocess.run(["curl", "-s", "-m", "40", "-A", "Mozilla/5.0",
                        f"https://www.daybuy.tw/costco/{pid}/"],
                       capture_output=True, text=True).stdout
    return parse_page(h)

def main():
    os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    ids = dict(已知ID)
    data = {"event": {"name": "Costco 台灣 2026 黑色購物節", "start": "2026-11-23", "end": "2026-12-06",
                      "hours": "黑鑽會員 07:30 優先入場／金星・商業會員 08:30 開放入場",
                      "extra": "黑鑽卡 2% + 富邦信用卡 2% 共 4% 回饋；11/27 線上單筆滿 $8,800 代碼 26black 折 $880",
                      "official": "https://www.costco.com.tw/blackfriday",
                      "fb": "https://www.facebook.com/TAIWAN.COSTCO/"},
            "updated": datetime.datetime.now().astimezone().strftime("%Y-%m-%d %H:%M CST"), "days": {}}
    first_src = {}  # item_no -> 首次出現時的來源標記（累加制沿用）
    id_cache = load_id_cache()
    for d, pidv in ids.items():
        id_cache.setdefault(d + ":m", pidv)
    for d in sorted(DAYS):
        mid, tid = None, None
        try:
            mid, tid = discover2(d)
        except Exception as e:
            print(f"{d} discover fail: {e}", file=sys.stderr)
        # 限流/抓取失敗時退回快取，已公布的日期不可從站上消失
        cm = id_cache.get(d + ":m"); ct = id_cache.get(d + ":t")
        mid = mid or cm
        tid = tid or ct
        if mid: id_cache[d + ":m"] = mid
        if tid: id_cache[d + ":t"] = tid
        pid = mid or tid
        if not pid:
            continue
        rows = []
        try:
            rows = fetch_rows(pid)
        except Exception as e:
            print(f"{d} fetch fail: {e}", file=sys.stderr)
        # 來源標注（累加制）：
        #  a) 出現在本日「優惠預告中」貼文（＝前一日 16:00 官方公告品）→ announced
        #  b) 以前出現過 → 沿用首次出現時的來源（沿用品的原始公告日在前面的迭代已標好）
        #  c) 首次出現且不在本日預告貼文 → sighting（當日賣場目擊加碼）
        announced = set()
        if tid:
            try:
                announced = {r["item_no"] for r in fetch_rows(tid)}
            except Exception as e:
                print(f"{d} teaser fetch fail: {e}", file=sys.stderr)
        for r in rows:
            no = r["item_no"]
            if no in announced or not tid:
                # 在本日預告貼文內，或該日無預告貼文資料（早期天數）→ 官方公告
                r["source"] = "announced"
            elif no in first_src:
                r["source"] = first_src[no]
            else:
                r["source"] = "sighting"
            first_src.setdefault(no, r["source"])
        if rows:
            data["days"][d] = rows
            na = sum(1 for r in rows if r["source"] == "announced")
            print(d, len(rows), f"(官方公告 {na}／賣場目擊 {len(rows)-na})")
        else:
            print(f"{d} parsed 0 items", file=sys.stderr)
    # 人工回填（官方 FB 已公告但 daybuy 尚未整理發文的日子；來源＝官方 16:00 公告）
    try:
        manual = json.load(open("scripts/manual_days.json", encoding="utf-8"))
        def norm(nm):
            # 去括號內容與空白後比對，避免「XX（每公斤）」vs「XX」判不同而重複
            return re.sub(r"[（(].*?[)）]", "", nm).replace(" ", "").lower()
        for d, rows in manual.items():
            cur = data["days"].get(d, [])
            have = {norm(r["name"]) for r in cur}
            added = 0
            for r in rows:
                r["source"] = "announced"
                r.setdefault("img", "")
                if norm(r["name"]) not in have:
                    cur.append(r); have.add(norm(r["name"])); added += 1
            if cur:
                data["days"][d] = cur
            if added:
                print(d, "manual +%d（官方 FB 公告回填，daybuy 尚未發文）" % added)
    except FileNotFoundError:
        pass
    os.makedirs("site/data", exist_ok=True)
    save_id_cache(id_cache)
    json.dump(data, open("site/data/deals.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    total = sum(len(v) for v in data["days"].values())
    print(f"WROTE site/data/deals.json: {len(data['days'])} days, {total} items")

if __name__ == "__main__":
    main()
