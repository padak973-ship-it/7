"""브리핑 즉시 1회 실행 (테스트용)"""
import sys, os, json
sys.path.append('C:/KOSPI200_Trading')
os.environ['PYTHONIOENCODING'] = 'utf-8'
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

from core.briefing import build_full_briefing

print("브리핑 생성 중...")
briefing_text, data = build_full_briefing()

# 저장
with open('last_briefing.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, default=str, indent=2)

print("\n" + "="*60)
print(briefing_text)
print("="*60)
print(f"\n대장주: {len(data['flagship'])}종목")
print(f"단기추천: {len(data['short'])}종목")
print(f"장기추천: {len(data['long'])}종목")
print(f"\n데이터 저장: last_briefing.json")
print("웹서버 실행: python main.py 후 http://localhost:5000")
