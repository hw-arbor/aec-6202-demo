#!/usr/bin/env python3
"""從 CelesTrak 下載儀表板用的衛星 TLE（免費公開資料），寫到儀表板資料夾的 tle.txt。
離線或下載失敗時不動舊檔，儀表板會沿用上次的資料。
CelesTrak 要求不要太頻繁抓取：排程每 6 小時一次即可。
用法：python3 update_tle.py [輸出檔，預設 /opt/aec6202-dashboard/tle.txt]
"""
import os, sys, tempfile, urllib.request

SATS = {60530: "TORO", 44349: "FORMOSAT 7-1", 66666: "FORMOSAT-8A",  # 台灣版（arbor / pyras）
        43065: "GCOM-C (SHIKISAI)", 38337: "GCOM-W (SHIZUKU)", 39766: "ALOS-2 (DAICHI-2)", 42738: "QZS-2 (MICHIBIKI-2)"}  # 日本版（shinden-ja / shinden-en）
OUT = sys.argv[1] if len(sys.argv) > 1 else "/opt/aec6202-dashboard/tle.txt"
URL = "https://celestrak.org/NORAD/elements/gp.php?CATNR={}&FORMAT=TLE"

def fetch(catnr):
    req = urllib.request.Request(URL.format(catnr), headers={"User-Agent": "aec6202-dashboard/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        lines = [l.rstrip() for l in r.read().decode("utf-8", "replace").splitlines() if l.strip()]
    print("CelesTrak:", lines[0] if lines else "?")
    l1 = next(l for l in lines if l.startswith("1 "))
    l2 = next(l for l in lines if l.startswith("2 "))
    if int(l1[2:7]) != catnr or int(l2[2:7]) != catnr:
        raise ValueError("NORAD 編號不符")
    return l1, l2

def main():
    old = {}
    if os.path.exists(OUT):  # 個別衛星抓不到時保留舊資料
        L = open(OUT, encoding="utf-8").read().splitlines()
        for i, l in enumerate(L):
            if l.startswith("1 ") and i + 1 < len(L):
                old[int(l[2:7])] = (L[i - 1] if i else "", l, L[i + 1])
    out, ok = [], 0
    for catnr, name in SATS.items():
        try:
            l1, l2 = fetch(catnr); out += [name, l1, l2]; ok += 1
        except Exception as e:
            print(f"{name} ({catnr}) 下載失敗：{e}", file=sys.stderr)
            if catnr in old:
                out += list(old[catnr])
    if not ok:
        print("全部下載失敗（可能離線），保留舊檔", file=sys.stderr); return 1
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(OUT) or ".")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    os.chmod(tmp, 0o644); os.replace(tmp, OUT)
    print(f"已更新 {ok}/{len(SATS)} 顆衛星 → {OUT}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
