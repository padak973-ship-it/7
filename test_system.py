import sys, os
sys.path.append('C:/KOSPI200_Trading')

print("=== 모듈 임포트 테스트 ===")
from core.signals import fetch, get_conviction, get_technical_snapshot
print("signals OK")
from core.macro import get_macro_snapshot, format_macro_summary
print("macro OK")
from core.news_fetcher import fetch_rss_news
print("news_fetcher OK")
from core.scanner import run_flagship_scan, run_short_scan, run_long_scan
print("scanner OK")
from core.briefing import build_full_briefing
print("briefing OK")
from web.app import app
print("web OK")

print()
print("=== 매크로 스냅샷 ===")
snap = get_macro_snapshot()
print(format_macro_summary(snap))

print()
print("=== 삼성전자 시그널 ===")
df = fetch("005930.KS", days=200)
conv, direction, which = get_conviction(df)
print(f"합의도: {conv}  방향: {direction}")
print(f"시그널: {which}")
s = get_technical_snapshot(df)
print(f"현재가: {s['close']:,.0f}원  RSI: {s['rsi']:.1f}  ADX: {s['adx']:.1f}")
print(f"이치모쿠 구름 위: {s['above_cloud']}  EMA200 위: {s['above_ema200']}")

print()
print("=== 대장주 스캔 (5종목) ===")
from config import FLAGSHIP_STOCKS
from core.macro import calc_news_score
short_flagship = dict(list(FLAGSHIP_STOCKS.items())[:3])
from core.scanner import scan_flagship
for ticker, name in short_flagship.items():
    r = scan_flagship(ticker, name, snap)
    if r:
        print(f"{name}: {r['action_label']}  신호={r['conviction']}  RSI={r['rsi']:.0f}")
    else:
        print(f"{name}: 스캔 실패")

print()
print("=== 웹서버 테스트 ===")
with app.test_client() as c:
    res = c.get("/")
    print(f"GET /  ->  {res.status_code}")
    res2 = c.get("/api/data")
    print(f"GET /api/data  ->  {res2.status_code}")

print()
print("=== 전체 테스트 완료 ===")
