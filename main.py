"""
Railway 배포 엔트리포인트
Flask + APScheduler 단일 프로세스
"""
import threading
import os
import sys
import json
import pytz
from datetime import datetime, date

# Ensure project root is always on sys.path regardless of PYTHONPATH env
_root = os.path.dirname(os.path.abspath(__file__))
if _root not in sys.path:
    sys.path.insert(0, _root)
if '/app' not in sys.path:
    sys.path.insert(0, '/app')

from apscheduler.schedulers.background import BackgroundScheduler
from web.app import app
from config import BRIEFING_HOUR_KST, BRIEFING_MINUTE_KST

KST = pytz.timezone('Asia/Seoul')
DATA_FILE = os.path.join(os.path.dirname(__file__), 'last_briefing.json')


def _load_briefing_data():
    try:
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception:
        return None


def _needs_initial_briefing():
    """데이터가 없거나 오늘 날짜 브리핑이 아니면 True"""
    data = _load_briefing_data()
    if not data:
        return True
    try:
        generated = datetime.fromisoformat(data['generated_at'])
        return generated.date() < date.today()
    except Exception:
        return True


def run_price_check():
    """5분 주기: 가격 갱신 + 급등/급락 알림 체크"""
    data = _load_briefing_data()
    if not data:
        return
    flagship = data.get('flagship', [])
    short    = data.get('short', [])
    long_    = data.get('long', [])
    try:
        from core.price_cache import update_prices
        update_prices(flagship, short, long_)
    except Exception as e:
        print(f'[가격갱신] 오류: {e}')
    try:
        from core.alerts import check_and_save
        alerts = check_and_save(flagship, short, long_)
        if alerts:
            print(f'[알림] {len(alerts)}건: {", ".join(a["name"] for a in alerts)}')
    except Exception as e:
        print(f'[알림체크] 오류: {e}')


def run_briefing():
    """전체 브리핑 생성 + 저장"""
    from core.briefing import build_full_briefing
    now = datetime.now(KST)
    print(f'\n[브리핑] 실행: {now.strftime("%Y-%m-%d %H:%M KST")}')
    try:
        briefing_text, data = build_full_briefing()
        with open(DATA_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, default=str, indent=2)
        print(f'[브리핑] 완료  단기:{len(data.get("short",[]))}  장기:{len(data.get("long",[]))}')
        run_price_check()
    except Exception as e:
        import traceback
        print(f'[브리핑] 오류: {e}')
        traceback.print_exc()


def start_scheduler():
    scheduler = BackgroundScheduler(timezone=KST)

    # 주중 오전 7시 정규 브리핑
    scheduler.add_job(
        run_briefing, trigger='cron',
        day_of_week='mon-fri',
        hour=BRIEFING_HOUR_KST, minute=BRIEFING_MINUTE_KST,
        timezone=KST, misfire_grace_time=300,
    )
    # 장중(8~16시) 5분마다 가격 갱신 + 알림 체크
    scheduler.add_job(
        run_price_check, trigger='cron',
        day_of_week='mon-fri',
        hour='8-16', minute='*/5',
        timezone=KST,
    )

    scheduler.start()
    print(f'[스케줄러] 브리핑 {BRIEFING_HOUR_KST:02d}:{BRIEFING_MINUTE_KST:02d} KST / 가격갱신 5분 주기')

    # 첫 실행 시 또는 오늘 데이터 없으면 즉시 브리핑 실행
    if _needs_initial_briefing():
        print('[초기화] 브리핑 데이터 없음 → 즉시 실행')
        t = threading.Thread(target=run_briefing, daemon=True)
        t.start()
    else:
        print('[초기화] 오늘 브리핑 데이터 존재 → 스킵')

    return scheduler


if __name__ == '__main__':
    scheduler = start_scheduler()
    port = int(os.environ.get('PORT', 5000))
    print(f'[웹서버] http://0.0.0.0:{port} 시작')
    app.run(host='0.0.0.0', port=port, debug=False, use_reloader=False)
