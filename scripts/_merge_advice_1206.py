#!/usr/bin/env python3
# 2026-12-06 06:00 社群心得回填：先驗證 key 存在再合併
import json, os, sys

base = os.path.expanduser('~/costco-bf-2026/site/data')
deals = json.load(open(os.path.join(base, 'deals.json')))
advice = json.load(open(os.path.join(base, 'advice.json')))

valid = set()
for day_rows in deals['days'].values():
    for it in day_rows:
        no = str(it.get('item_no') or '')
        if no:
            valid.add(no)

new = {
    "160243": {
        "v": "buy",
        "note": "13吋 iPad Air M4 512GB 特價34,899，比 Apple 官網42,400現省7,501，是本波 Apple 品項價差最大的一檔，媒體與社群一致認定值得趁最後兩日入手。",
        "srcs": [
            {"t": "NOWnews", "u": "https://nownews.com/news/6898367"},
            {"t": "UDN", "u": "https://udn.com/news/story/7270/9920604"}
        ]
    },
    "158000": {
        "v": "buy",
        "note": "AirPods Pro 3 賣場常態價6,699、PChome 6,599，黑五5,999已低於各管道低點、比官網7,490省1,491；FB社團首批買家大讚配戴無異物感，含90天退貨保障，屬檔期低價。",
        "srcs": [
            {"t": "NOWnews", "u": "https://nownews.com/news/6898367"},
            {"t": "FB社團經驗老實說", "u": "https://inews.setn.com/news/1755602"},
            {"t": "3C比價", "u": "https://ch3c.tw/blog/airpods-pro-3-taiwan-black-friday-pchome-costco-price"}
        ]
    },
    "164136": {
        "v": "buy",
        "note": "Apple Watch SE3 44mm 好市多常規售價約8,299，黑五7,689再創新低、比官網8,900省1,211；SE3 睽違三年更新主打高性價比，評測認為入門最划算，要穿就趁這兩天。",
        "srcs": [
            {"t": "NOWnews", "u": "https://nownews.com/news/6898367"},
            {"t": "自由3C實測", "u": "https://3c.ltn.com.tw/news/63461"}
        ]
    },
    "159006": {
        "v": "wait",
        "note": "24K古法錘紋戒指11公克折3,700後74,299（約6,754/克），比好市多自家110厘計價金約5,227/克仍溢價近3成；分析文指好市多金飾工錢偏高、投資保值建議買金條或回銀樓，純配戴送禮可入、講究每克單價建議觀望。",
        "srcs": [
            {"t": "日常有解-Costco黃金分析", "u": "https://tyaward.com.tw/%E5%95%86%E6%A5%AD/costco%e7%9a%84%e9%bb%83%e9%87%91%e6%9c%89%e6%af%94%e8%bc%83%e4%be%bf%e5%ae%9c%e5%97%8e/"},
            {"t": "AppleALMOND", "u": "https://applealmond.com/posts/334783"}
        ]
    },
    "164651": {
        "v": "buy",
        "note": "Dyson HT01 二合一吹風直髮器：公司貨網購常態9,799起（新光三越12,900），7,999已是公司貨明顯低價；Dcard/PTT熱議正面、髮量多用戶讚「吹夾一步搞定每天多睡15分鐘」，比價網6,500～6,900多為水貨無原廠保固，要保固選這檔。",
        "srcs": [
            {"t": "BigGo比價", "u": "https://biggo.com.tw/s/dyson%20HT01"},
            {"t": "粉圓爸開箱", "u": "https://jayhellola.com/dyson-airstrait-hair-straightener"},
            {"t": "Pixnet 7款評比", "u": "https://fanfan-select.pixnet.net/blog/posts/892413573312166585"}
        ]
    },
    "162974": {
        "v": "buy",
        "note": "BALMUDA ReBaker 台灣公司貨常態價7,299～7,990，黑五4,989直接跌破日本當地價折算（日本含稅¥25,300≈5,268），且日本版100V海外不保固；回烤麵包/炸物口碑極佳，是這檔廚房家電最低價之一。",
        "srcs": [
            {"t": "TravPrice日台比價", "u": "https://travprice.com/journal/guide-balmuda-japan-vs-taiwan"},
            {"t": "Cool3c", "u": "https://cool3c.com/article/249033"}
        ]
    },
    "133424": {
        "v": "buy",
        "note": "Seagate Expansion 10TB（STKP10000400）8,189≈每TB 819元，Reddit DataHoarder 視同撿價帶；Seagate 客服確認內芯為 Barracuda Pro CMR（7200RPM），適合備份／冷存放，不建議NAS重寫場景；大容量外接盤此價划算。",
        "srcs": [
            {"t": "Reddit DataHoarder拆機討論", "u": "https://reddit.com/r/DataHoarder/comments/p5bezz/seagate_10tb_external_old_steb_or_new_stkp/"},
            {"t": "Reddit CMR/SMR討論", "u": "https://reddit.com/r/DataHoarder/comments/1kcspey/is_the_seagate_extrenal_hdd_model_stkp10000400"}
        ]
    },
    "163984": {
        "v": "wait",
        "note": "WAYMAX 是台灣滑板車領導品牌、全台30門市售後佳，V1 折2,000後7,999對品牌來說是低價；但社群一致提醒電動車道/道路法規限制多，僅適合廠區莊園等私有場域或短程代步，購買前想清楚路權再下手。",
        "srcs": [
            {"t": "小妞生活-R10開箱", "u": "https://may1215.tw/11406964773-2"},
            {"t": "日常有解-X9法規解析", "u": "https://tyaward.com.tw/uncategorized/%E5%A5%BD%E5%B8%82%E5%A4%9A%E6%9C%89%E8%B3%A3%E9%9B%BB%E5%8B%95%E6%BB%91%E6%9D%BF%E8%BB%8A%E5%97%8E"}
        ]
    },
    "162751": {
        "v": "wait",
        "note": "MIO MIVUE 906W 折740後2,859：Mio 品牌整體口碑穩（8系列/U-CAR 960WD評測畫質在水準之上），但906W型號本身查不到台灣人使用心得，屬暫無社群評價，建議到店試拍夜間車牌再決定。",
        "srcs": [
            {"t": "U-CAR 960WD評測(同門機型)", "u": "https://am.u-car.com.tw/am/article/88941"}
        ]
    }
}

missing = [k for k in new if k not in valid]
if missing:
    print('REJECT missing item_no:', missing)
    sys.exit(1)

advice.update(new)
out = os.path.join(base, 'advice.json')
with open(out, 'w', encoding='utf-8') as f:
    json.dump(advice, f, ensure_ascii=False, indent=1)
# re-parse verify
json.load(open(out))
print('OK total keys:', len(advice))
