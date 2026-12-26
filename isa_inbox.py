"""
저장된 잔고 읽기. 잔고는 현황표(isa.html)에서 고치고, Actions 변수 HOLDINGS_JSON에 저장된다.

⚠️ 이 저장소는 공개 저장소이고 Actions 로그도 공개된다. 보유 수량·금액은 절대 print 하지 않는다.
"""

import json
import os
from pathlib import Path

LOCAL_HOLDINGS = Path(__file__).parent / "holdings.json"   # 로컬 시험용 (.gitignore)
VAR_NAME = "HOLDINGS_JSON"


def load_holdings() -> dict | None:
    """1순위 환경변수 HOLDINGS_JSON(Actions 변수), 2순위 로컬 holdings.json."""
    raw = os.environ.get(VAR_NAME, "").strip()
    if not raw and LOCAL_HOLDINGS.exists():
        raw = LOCAL_HOLDINGS.read_text(encoding="utf-8")
    if not raw:
        return None
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        print("⚠️  HOLDINGS_JSON 형식 오류 (내용은 표시하지 않음)")
        return None
    return data if isinstance(data, dict) else None


def has_balance(h: dict | None) -> bool:
    """잔고가 한 번이라도 저장됐는지."""
    return bool(h and h.get("updated") and isinstance(h.get("holdings"), dict))
