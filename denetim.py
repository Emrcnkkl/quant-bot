#!/usr/bin/env python3
"""
Canlı kayıt denetimi: bot gerçekten düzgün çalışıyor mu?  Kullanım: python3 denetim.py
  1) Yarım mum: history.json'daki kapanışlar gerçek kapanışlarla aynı mı?
  2) Eksik gün: endeksin işlem gördüğü ama kaydı olmayan günler
  3) İsabet: sinyalden sonra ertesi açılışta alınsaydı, aynı günkü tüm hisselerin ortalamasına göre ne olurdu?
  4) Canlı portföy: live.json, endeksle karşılaştırma
Hiçbir dosyayı değiştirmez.
"""
import json
import os

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))


def compare_closes(history: list[dict], close: pd.DataFrame) -> list[tuple[str, int, int]]:
    """Gerçek kapanıştan %0,3'ten fazla sapan hisse sayısı (gün, sapan, kontrol edilen)."""
    out = []
    for h in history:
        d = pd.Timestamp(h["date"])
        if d not in close.index:
            continue
        real = close.loc[d]
        pairs = [(v[2], real.get(t)) for t, v in h["signals"].items() if pd.notna(real.get(t))]
        out.append((h["date"], sum(abs(a / b - 1) > 0.003 for a, b in pairs), len(pairs)))
    return out


def forward(history: list[dict], opn: pd.DataFrame, close: pd.DataFrame, days: int) -> pd.DataFrame:
    """Ertesi açılıştan `days` gün sonraki kapanışa getiri ve aynı gün tüm hisselerin ortalamasına fark (%)."""
    rows = []
    for h in history:
        d = pd.Timestamp(h["date"])
        if d not in close.index:
            continue
        i = close.index.get_loc(d)
        if i + days >= len(close):
            continue
        r = (close.iloc[i + days] / opn.iloc[i + 1] - 1).reindex(list(h["signals"])).dropna() * 100
        for t, v in h["signals"].items():
            if t in r.index:
                rows.append((h["date"], v[0], r[t], r[t] - r.mean()))
                if len(v) > 3 and v[3]:
                    rows.append((h["date"], "GÜÇLÜ AL", r[t], r[t] - r.mean()))
    return pd.DataFrame(rows, columns=["gün", "sinyal", "getiri", "fark"])


def main() -> None:
    import yfinance as yf
    history = json.load(open(os.path.join(HERE, "history.json"), encoding="utf-8"))
    live = json.load(open(os.path.join(HERE, "live.json"), encoding="utf-8"))
    tickers = sorted({t for h in history for t in h["signals"]})
    raw = yf.download([t + ".IS" for t in tickers] + ["XU030.IS"], start=history[0]["date"],
                      auto_adjust=False, progress=False, threads=4)
    raw.index = pd.to_datetime(raw.index).tz_localize(None).normalize()
    close = raw["Close"].rename(columns=lambda c: c.replace(".IS", ""))
    opn = raw["Open"].rename(columns=lambda c: c.replace(".IS", ""))
    idx = close.pop("XU030").dropna()
    opn = opn.drop(columns="XU030")
    close, opn = close.reindex(idx.index), opn.reindex(idx.index)

    print(f"Kayıt: {history[0]['date']} – {history[-1]['date']} · {len(history)} gün\n")
    bad = [(d, k, n) for d, k, n in compare_closes(history, close) if n and k > n * 0.25]
    print("1) Yarım mumla kaydedilen günler:", ", ".join(f"{d} ({k}/{n} hisse)" for d, k, n in bad) or "yok ✓")
    have = {h["date"] for h in history}
    miss = [str(d.date()) for d in idx.index if str(d.date()) not in have and str(d.date()) < history[-1]["date"]]
    print("2) Kaydı olmayan işlem günleri:", ", ".join(miss) or "yok ✓")
    print("\n3) Sinyal isabeti (fark = aynı günkü tüm hisselerin ortalamasına göre, puan)")
    for n in (5, 10, 20):
        f = forward(history, opn, close, n)
        if f.empty:
            continue
        g = f.groupby("sinyal").agg(gözlem=("getiri", "size"), getiri=("getiri", "mean"), fark=("fark", "mean"),
                                    ortalamayı_geçen=("fark", lambda x: (x > 0).mean() * 100))
        print(f"   {n} gün sonra ({f['gün'].nunique()} farklı gün):")
        print("   " + g.round(2).to_string().replace("\n", "\n   "))
    p0, p1 = live["points"][0], live["points"][-1]
    print(f"\n4) Canlı portföy {p0['date']} – {p1['date']}: %{(p1['value'] / p0['value'] - 1) * 100:+.2f} · "
          f"BIST30 %{(p1['bench'] / p0['bench'] - 1) * 100:+.2f} · {len(live['events'])} işlem")


if __name__ == "__main__":
    main()
