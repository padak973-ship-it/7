import json
import os
import sys
import pytz
from datetime import datetime
from apscheduler.schedulers.blocking import BlockingScheduler

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from config import BRIEFING_HOUR_KST, BRIEFING_MINUTE_KST
from core.briefing import build_full_briefing
from bot.telegram_bot import send_briefing

DATA_FILE = os.path.join(os.path.dirname(__file__), 'last_briefing.json')
KST = pytz.timezone('Asia/Seoul')


def save_data(data_dict):
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data_dict, f, ensure_ascii=False, default=str, indent=2)
    print(f"[스케줄러] 데이터 저장 완료: {DATA_FILE}")


def run_briefing():
    now = datetime.now(KST)
    print(f"\n{'='*60}")
    print(f"[브리핑] 실행 시작: {now.strftime('%Y-%m-%d %H:%M:%S KST')}")
    print(f"{'='*60}")

    try:
        briefing_text, data = build_full_briefing()

        # 데이터 저장 (웹에서 읽음)
        save_data(data)

        # 텔레그램 전송
        send_briefing(briefing_text)

        print(f"[브리핑] 완료 ✓")
        print(f"  대장주: {len(data.get('flagship', []))}종목")
        print(f"  단기추천: {len(data.get('short', []))}종목")
        print(f"  장기추천: {len(data.get('long', []))}종목")
        print(briefing_text[:500] + "..." if len(briefing_text) > 500 else briefing_text)

    except Exception as e:
        import traceback
        print(f"[브리핑] 오류: {e}")
        traceback.print_exc()


def main():
    print(f"[스케줄러] 시작")
    print(f"  매일 {BRIEFING_HOUR_KST:02d}:{BRIEFING_MINUTE_KST:02d} KST (주중)")

    scheduler = BlockingScheduler(timezone=KST)

    # 주중(월~금) 오전 7시 실행
    scheduler.add_job(
        run_briefing,
        trigger='cron',
        day_of_week='mon-fri',
        hour=BRIEFING_HOUR_KST,
        minute=BRIEFING_MINUTE_KST,
        timezone=KST,
        id='morning_briefing',
        name='모닝 브리핑',
        misfire_grace_time=300,
    )

    # 즉시 1회 실행 (테스트용 - 프로덕션에서는 주석처리)
    now = datetime.now(KST)
    if os.environ.get('RUN_NOW', '').lower() == 'true':
        print("[스케줄러] RUN_NOW=true → 즉시 실행")
        run_briefing()

    print(f"[스케줄러] 대기 중... (Ctrl+C로 종료)")
    try:
        scheduler.start()
    except (KeyboardInterrupt, SystemExit):
        print("[스케줄러] 종료")


if __name__ == '__main__':
    main()
