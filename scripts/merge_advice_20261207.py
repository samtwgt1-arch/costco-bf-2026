#!/usr/bin/env python3
import json, sys

DEALS = '/home/captor/costco-bf-2026/site/data/deals.json'
ADVICE = '/home/captor/costco-bf-2026/site/data/advice.json'

deals = json.load(open(DEALS))
valid_nos = set()
for rows in deals['days'].values():
    for r in rows:
        valid_nos.add(str(r.get('item_no')))

new = {
  "164623": {"v":"buy","note":"ETtoday 證實原價 4799 特價 3799 省 1000，同系列 PChome 售價 6811 起，吹風＋直髮雙功能口碑佳，屬近期低價。","srcs":[{"t":"ETtoday","u":"https://ettoday.net/news/20261202/3282013.htm"},{"t":"PChome","u":"https://24h.pchome.com.tw/prod/DMAH7J-A900K71XP"}]},
  "159899": {"v":"buy","note":"新品上市價 4999、黑五 3979 省 1020；Amazon.de 4.4 星、測試稱小體積低音均衡，但 SE 版無麥克風（不能講話/語音助理），介意者注意。","srcs":[{"t":"daybuy","u":"https://daybuy.tw/costco/255529"},{"t":"Reddit","u":"https://www.reddit.com/r/bose/comments/189i06b/is_bose_soundlink_flex_se_at_costco_a_good_deal/?tl=zh-hant"},{"t":"testberichte.de","u":"http://www.testberichte.de/p/bose-tests/soundlink-flex-se-2nd-gen-testbericht.html"}]},
  "162970": {"v":"buy","note":"日本電商口碑佳：直立收納超省空間、火力足、可低溫調理，日本部落客大推「買了就後悔沒早買」；台灣代理貨源稀有，喜歡日式桌邊料理可入手。","srcs":[{"t":"日本部落格","u":"https://ameblo.jp/cori-chan-life/entry-12937643910.html"},{"t":"樂天評論","u":"https://review.rakuten.co.jp/item/1/196113_10018626/1.1/"}]},
  "592906": {"v":"wait","note":"德國品牌雙溫控口碑穩（BSS 過熱斷電、可機洗），但「長效型 TS26 無自動關機」是比較評測明確提醒的短板，怕忘關機者建議改選有定時關機的 TP 系列。","srcs":[{"t":"3C找艾比","u":"https://3cpick.com/articles/beurer-electric-blanket-review"},{"t":"好市多社團","u":"https://www.facebook.com/groups/2469367233335424/posts/4830908860514571/"}]},
  "163007": {"v":"buy","note":"英國 Expert Reviews 稱其設計/靜音/續航一流、剃淨度直逼 Panasonic 旗艦；缺點是粗硬鬍或兩天以上鬍根會拉扯、無邊角修剪器，原價 2899 特價 2299，常出差每日刮鬍者適合。","srcs":[{"t":"Expert Reviews","u":"https://www.expertreviews.co.uk/beauty-wellness/hair-care-grooming/laifen-p3-electric-shaver-review"},{"t":"Gadget Flow","u":"https://thegadgetflow.com/blog/laifen-p3-review"}]},
  "154389": {"v":"buy","note":"原價 2899 特價 2139 省 760；米寶實測 3.5 Previa 一次啟動成功，打氣/救車/行動電源/照明四合一，黑五社團熱銷款，家有老車冬季防沒電實用。","srcs":[{"t":"米寶實測FB","u":"https://www.facebook.com/mibo.tw/posts/1266585028837995/"},{"t":"NOWnews","u":"https://www.nownews.com/news/6897191"},{"t":"YouTube開箱","u":"https://www.youtube.com/watch?v=V2A30Ny3L-8"}]},
  "162751": {"v":"buy","note":"好市多官網同規格 906W 單機原價 3699，黑五 2859 省 840；Mio 為在台品牌測速預警完善，T客邦/U-CAR 對同系列評測正面，屬常规價偏低。","srcs":[{"t":"好市多官網","u":"https://www.costco.com.tw/Sports-Lifestyle/Automotive/Automotive/Mio-Mivue-906W-4K-Dash-Camera-Wi-Fi-GPS-Mivue-E35-2K-HDR-Rear-Camera-with-32GB-Micro-SD-Card/p/163084"},{"t":"U-CAR","u":"https://am.u-car.com.tw/am/article/88941"}]},
  "161097": {"v":"buy","note":"艾美特為好市多每年常態合作品牌，社團多輪討論口碑穩定、售後方便；電暖爐屬季節剛需，冬季來臨前 1999 入手時機合理。","srcs":[{"t":"好市多社團","u":"https://www.facebook.com/groups/2469367233335424/posts/4796809867257804/"},{"t":"喵爸開箱文","u":"https://wasai117.pixnet.net/blog/posts/9577351632"}]},
  "142941": {"v":"buy","note":"daybuy 歷史價軌跡：2024/09 與 2025/09 均 3499、本次原價 3479，黑五 2599 約省 26%、近期低價；Home Tester Club 114 評 4.6 星、96% 推薦，法國製再生鋁鍋身。","srcs":[{"t":"daybuy歷史價","u":"https://www.daybuy.tw/costco/119544"},{"t":"Home Tester Club","u":"https://www.hometesterclub.com/au/en/reviews/tefal-renew-black-induction-ceramic-frypan-28cm"}]},
  "163028": {"v":"buy","note":"ETtoday 證實原價 3799 特價 2999 省 800；304 不鏽鋼三層複合鍋身雙鍋雙蓋，同規格市價常見 3500 起，鍋具換新窗口可入。","srcs":[{"t":"ETtoday","u":"https://ettoday.net/news/20261130/3280846.htm"},{"t":"daybuy","u":"https://daybuy.tw/costco/275961"}]},
  "156014": {"v":"buy","note":"FlexiSpot 為升降桌領導品牌，使用者評測稱馬達靜音結構穩（手動款無馬達更無噪音疑慮）；手動升降桌 1439 好入手，但承重與行程較電動款精簡，重度多螢幕使用者先现场确认規格。","srcs":[{"t":"E7系列評測","u":"https://zh-tw.androidsis.com/Flexispot-E7-Pro%E8%A9%95%E6%B8%AC%EF%BC%9A%E5%8D%87%E7%B4%9A%E5%88%B0%E9%AB%98%E9%9A%8E%E5%8F%AF%E8%AA%BF%E9%AB%98%E6%A1%8C%E5%BE%8C%E7%9A%84%E9%AB%94%E9%A9%97"},{"t":"Reddit","u":"https://reddit.com/r/StandingDesk/comments/1gyq0ip/flexispot_e7_plus_review"}]},
}

# 驗證 key 必須存在
bad = [k for k in new if k not in valid_nos]
if bad:
    print('INVALID KEYS:', bad); sys.exit(1)

adv = json.load(open(ADVICE))
before = len(adv)
adv.update(new)
json.dump(adv, open(ADVICE,'w'), ensure_ascii=False, indent=1)

# 驗證可解析 + 無簡體
check = json.load(open(ADVICE))
print('merged:', before, '->', len(check))
import re
simplified = re.findall(r'[这对比来时说让经过应们气单位们么发变见到观测试级回复购]', json.dumps(new, ensure_ascii=False))
print('simplified-chars found:', set(simplified) if simplified else 'NONE')
