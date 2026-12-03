# -*- coding: utf-8 -*-
"""Merge 2026-12-04 advice batch into site/data/advice.json (validates keys vs deals.json)."""
import json, os, sys

base = os.path.expanduser('~/costco-bf-2026')
deals = json.load(open(os.path.join(base, 'site/data/deals.json')))
valid = set()
for day_rows in deals['days'].values():
    for r in day_rows:
        if r.get('item_no'):
            valid.add(str(r['item_no']))

new = {
  "163490": {"v": "skip", "note": "SONY 75吋 BRAVIA 31 II（Y-75XR31TM2）：好市多原價66,999屬行情高標——Sony Store 優惠價69,900，但同級 BRAVIA 3 II（Y-75XR30M2）myfone 網路價僅33,155（含安裝回收）；53,599 未低於市場同規格帶，省1.3萬是建立在虛高原價上，建議比價後再說。", "srcs": [{"t": "Sony Store TW", "u": "https://store.sony.com.tw/product/Y-75XR31TM2"}, {"t": "myfone", "u": "https://www.myfone.com.tw/mfo/buy/prod/P0000203790502"}]},
  "164069": {"v": "buy", "note": "迪朗奇 ECAM290.63.SB 全自動義式咖啡機：FB「商品經驗老實說」社員級網友力推「操作簡單、附奶壺方便、公司多年使用證明耐用」；本檔原價27,899直接降25%到20,899，比上輪23,899更低；同型蝦皮通路約35,900（290.84 EVO 級），破兩萬關卡屬行情低點，愛喝現磨可衝。", "srcs": [{"t": "udn科技報", "u": "https://tech.udn.com/tech/story/123152/8387449"}, {"t": "Costco.tw", "u": "https://costco.com.tw/Televisions-Appliances/Kitchen-Appliances/Coffee-Machines-Blenders-Juicers/Delonghi-Automatic-Coffee-Maker-ECAM29063SB/p/164069"}]},
  "164647": {"v": "wait", "note": "Dyson HushJet HJ10 新品：9,299 已低於市場最低帶（Yahoo 購物 $11,662、網購常態 11,900 起），但 Threads 社群批 Dyson 空淨「CADR 值與定價不成比例、賣的是設計感」；追品牌與安靜可入，講求浄化效率建議同價位比較专业品牌。", "srcs": [{"t": "BigGo比價", "u": "https://biggo.com.tw/s/dyson%20HJ10%20HushJet"}, {"t": "Threads", "u": "https://www.threads.com/@rong10066/post/Dcd6hzKD73h/"}]},
  "157725": {"v": "buy", "note": "NINJA FOODI 氣炸燒烤爐（AG551 系）：Mobile01 開箱「在家烤牛排超有儀式感、實測惊喜」、Reddit r/Costco 會員稱「買過最棒的商品之一」；炙烤/氣炸/烘烤六合一、配件可洗碗機；7,779 折後屬該品類低價位，常煮肉類家庭值得收。", "srcs": [{"t": "Mobile01", "u": "https://www.mobile01.com/topicdetail.php?f=729&t=7316240"}, {"t": "Reddit", "u": "https://www.reddit.com/r/Costco/comments/pr11rf/"}]},
  "158532": {"v": "buy", "note": "Marshall Emberton II：好市多常態價 4,599、台灣市價硬到 6,490（IG 开箱帳號：「懂的人都知道必收」）；黑五 3,679 約市價 5.7 折，30 小時續航＋IP67，社群長期口碑款，這價不用猶豫。", "srcs": [{"t": "IG開箱", "u": "https://www.instagram.com/p/DWc6Bqdj4G0/"}, {"t": "FB購物情報", "u": "https://www.facebook.com/cocowine0205/posts/1531988308289438/"}]},
  "159280": {"v": "buy", "note": "TEMPUR 丹普星動枕：官方通路 TEMPUR 枕行情 3,000～10,000+，2,599 已是品牌門店價以下；瘋先生黑五清單把它列為必買；部落格長期心得「包覆支撐獨到」，惟感溫棉偏熱、枕芯不可水洗，怕熱者考慮涼感款。", "srcs": [{"t": "瘋先生", "u": "https://mrmad.com.tw/2026-costco-black-friday-1125"}, {"t": "Costco.tw", "u": "https://costco.com.tw/Furniture-Kitchen/Bedding/Pillows-Comforters-Blankets/TEMPUR-Ease-Support-Pillow-50-cm-X-31-cm-X-115-cm/p/159280"}]},
  "149146": {"v": "buy", "note": "VITAMIX E310 含隨行杯：好市多線上同規格「附隨行杯」款常態就掛 21,999，黑五 17,399 直接破官方常態價 21%；RTINGS 多用途評分 9.2、Food Network 評為 Best Overall，品牌 5 年保固，料理機玩家黑五價直接。", "srcs": [{"t": "Costco.tw", "u": "https://www.costco.com.tw/Vitamix/c/vitamix"}, {"t": "RTINGS", "u": "https://www.rtings.com/blender/reviews/vitamix/explorian-e310"}]},
  "584869": {"v": "wait", "note": "3.01 克拉圓鑽戒指 389,999（原價489,999）：好市多線上同款 3.0ct 18K白K VS2/I 只要 140,499、3.0ct 鉑金 VS1 掛 1,130,199——差價全在 4C；FB 社團共識「保障真貨、切工火光讚」但也有人吐槽「色級偏黃、淨度普通」；近 39 萬務必現場調 GIA 證書核對車工/成色/淨度再決定。", "srcs": [{"t": "Costco.tw鑽戒", "u": "https://www.costco.com.tw/Jewelry-Gold/Diamond/Diamond-Rings/c/110201"}, {"t": "風傳媒", "u": "https://www.storm.mg/lifestyle/4918116"}]},
  "2078691": {"v": "wait", "note": "0.5 克拉圓鑽戒指 27,199（折 20%）：暫無社群對本檔評價；參考好市多線上 1.0ct VS2/I 鉑金 95,499、0.3ct 18K黃K 29,999 的價差曲線，0.5ct 原價 33,999 偏高、折後僅與線上中位持平，非明显破盤；同樣建議核 GIA 證書 4C。", "srcs": [{"t": "Costco.tw鑽戒", "u": "https://www.costco.com.tw/Jewelry-Gold/Diamond/Diamond-Rings/c/110201"}]},
  "2105439": {"v": "wait", "note": "0.8 克拉圓鑽項鍊 67,999（折 20%）：暫無社群對本檔評價；上一波 0.6ct 14K白K 項鍊原價 34,099、黑五 27,099——0.8ct 掛 84,999 明顯高於該曲線，折後 67,999 不算便宜；建議與線上同克拉級距比價再決定。", "srcs": [{"t": "莉芙小姐黑五紀錄", "u": "https://travelerliv.com/costco-black-friday-2026"}]},
  "164623": {"v": "wait", "note": "追覓 AERO STRAIGHT 三合一吹風直髮器 AHG20W 3,799：暫無社群評價；追覓洗地機在 PTT 口碑佳（見 #164627）但吹護類新品資料少，建議賣場試機並比 DYAISON 級產品市價。", "srcs": [{"t": "daybuy", "u": "https://www.daybuy.tw/costco/286229/"}]},
}

bad = [k for k in new if k not in valid]
if bad:
    print('INVALID KEYS (not in deals.json):', bad)
    sys.exit(1)

path = os.path.join(base, 'site/data/advice.json')
data = json.load(open(path))
before = len(data)
added = [k for k in new if k not in data]
data.update(new)
json.dump(data, open(path, 'w'), ensure_ascii=False, indent=1)
check = json.load(open(path))
print(f'before={before} added={len(added)} total={len(check)} json_ok=True')
print('added keys:', added)
