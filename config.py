import os
from dotenv import load_dotenv
load_dotenv()

# === Telegram ===
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN", "")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "")

# === Claude API ===
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")

# === 대장주 (매일 모닝 브리핑) ===
FLAGSHIP_STOCKS = {
    "005930.KS": "삼성전자",
    "000660.KS": "SK하이닉스",
    "005380.KS": "현대차",
    "000270.KS": "기아",
    "035420.KS": "NAVER",
    "055550.KS": "신한지주",
    "068270.KS": "셀트리온",
    "069500.KS": "KODEX200",
}

# === 전체 스캔 대상 ===
ALL_STOCKS = {
    "005930.KS": "삼성전자",   "000660.KS": "SK하이닉스",  "009150.KS": "삼성전기",
    "373220.KS": "LG에너지솔루션","006400.KS": "삼성SDI",    "051910.KS": "LG화학",
    "003670.KS": "포스코퓨처엠", "247540.KS": "에코프로비엠",
    "005380.KS": "현대차",      "000270.KS": "기아",        "012330.KS": "현대모비스",
    "035420.KS": "NAVER",      "035720.KS": "카카오",      "066570.KS": "LG전자",
    "055550.KS": "신한지주",    "105560.KS": "KB금융",      "032830.KS": "삼성생명",
    "005490.KS": "POSCO홀딩스", "010130.KS": "고려아연",
    "028260.KS": "삼성물산",    "011200.KS": "HMM",         "003550.KS": "LG",
    "068270.KS": "셀트리온",    "069500.KS": "KODEX200",
}

SECTOR_MAP = {
    "반도체":    ["005930.KS","000660.KS","009150.KS"],
    "2차전지":   ["373220.KS","006400.KS","051910.KS","003670.KS","247540.KS"],
    "자동차":    ["005380.KS","000270.KS","012330.KS"],
    "IT/플랫폼": ["035420.KS","035720.KS","066570.KS"],
    "금융":      ["055550.KS","105560.KS","032830.KS"],
    "산업재":    ["005490.KS","010130.KS","028260.KS","011200.KS","003550.KS"],
    "바이오":    ["068270.KS"],
}

TICKER_SECTOR = {t: s for s, tl in SECTOR_MAP.items() for t in tl}

# === 전략 파라미터 ===
SHORT_PARAMS = {"stop_loss_pct": 0.03, "take_profit_pct": 0.08}
LONG_PARAMS  = {"stop_loss_pct": 0.05, "take_profit_pct": 0.15}

# === 글로벌 지표 ===
GLOBAL_TICKERS = {
    "^VIX": "VIX",  "KRW=X": "USD/KRW", "^GSPC": "S&P500",
    "^SOX": "SOX",  "^TNX": "US10Y",    "^DJI": "다우존스",
    "^IXIC": "나스닥",
}

# === 스케줄 ===
BRIEFING_HOUR_KST = 7
BRIEFING_MINUTE_KST = 0

NEWS_SOURCES = [
    # 미국 경제/증시
    "https://feeds.reuters.com/reuters/businessNews",
    "https://feeds.reuters.com/reuters/technologyNews",
    "https://rss.nytimes.com/services/xml/rss/nyt/Business.xml",
    "https://feeds.feedburner.com/businessinsider",
    # 반도체/AI/테크
    "https://news.google.com/rss/search?q=semiconductor+chip+AI+stock&hl=en-US&gl=US&ceid=US:en",
    "https://news.google.com/rss/search?q=NVIDIA+Samsung+SK+Hynix&hl=en-US&gl=US&ceid=US:en",
    # 한국 경제
    "https://www.hankyung.com/feed/economy",
    "https://www.mk.co.kr/rss/30000001/",
    "https://news.google.com/rss/search?q=코스피+반도체+삼성전자&hl=ko&gl=KR&ceid=KR:ko",
    # 매크로
    "https://news.google.com/rss/search?q=Fed+interest+rate+inflation+tariff&hl=en-US&gl=US&ceid=US:en",
]
