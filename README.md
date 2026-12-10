# 海事衛星 AI 智慧漁場監控平台（展示頁）

Demo only · Fishing, fleet & system data are simulated · Orbit data: CelesTrak · Not for commercial or navigational use

- ARBOR AEC-6202 版：https://hw-arbor.github.io/aec-6202-demo/arbor.html
- ARBOR AEC-6202 英文版：https://hw-arbor.github.io/aec-6202-demo/arbor_en.html
- PYRAS Super Router 版：https://hw-arbor.github.io/aec-6202-demo/pyras.html

衛星（TORO 60530、FORMOSAT 7-1 44349、FORMOSAT-8A 66666）位置與臺北過境時間以 CelesTrak 公開 TLE + satellite.js（MIT）SGP4 即時計算。
`.github/workflows/pages.yml` 發佈 `site/`，並每 6 小時更新 `site/tle.txt`；抓不到時頁面使用內建 TLE。
