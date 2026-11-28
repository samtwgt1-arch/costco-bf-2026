
## ⚠️ 發佈鐵律（Sam 要求）
GitHub Pages 實際服務 **gh-pages 分支**，main 只是原始碼。
任何資料/頁面變動後必須跑：
```bash
cd ~/costco-bf-2026 && python3 scripts/build_site.py && bash scripts/publish.sh && git add -A && git -c user.name=samtwgt1-arch -c user.email=samtwgt1-arch@users.noreply.github.com commit -m 'update' ; git push origin main
```
驗證：curl https://samtwgt1-arch.github.io/costco-bf-2026/data/deals.json 的 updated 時間有更新。
