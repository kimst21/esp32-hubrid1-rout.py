# ============================================================
# router.py
# Fast Router
# ============================================================

ON_WORDS = [
    "하이브리드 릴레이 온",
    "하이브리드 릴레이 on",
    "하이 브리드 릴레이 온",
    "하이 브리드 릴레이 on",
    "릴레이 온",
    "릴레이 on",
    "릴레이 켜",
    "릴레이 켜줘",
    "릴레이 켜 줘",
]

OFF_WORDS = [
    "하이브리드 릴레이 오프",
    "하이브리드 릴레이 off",
    "하이 브리드 릴레이 오프",
    "하이 브리드 릴레이 off",
    "릴레이 오프",
    "릴레이 off",
    "릴레이 꺼",
    "릴레이 꺼줘",
    "릴레이 꺼 줘",
]

DOOR_OPEN_WORDS = [
    "문 열어",
    "문열어",
    "문 열어줘",
    "문열어줘",
    "문 열어 줘",
    "문을 열어",
    "문을열어",
    "문을 열어줘",
    "문을열어줘",
]

DOOR_CLOSE_WORDS = [
    "문 닫아",
    "문닫아",
    "문 닫아줘",
    "문닫아줘",
    "문 닫아 줘",
    "문을 닫아",
    "문을닫아",
    "문을 닫아줘",
    "문을닫아줘",
]

def normalize(text: str) -> str:
    """공백 제거 및 소문자 변환"""
    return text.lower().replace(" ", "").strip()


def fast_router(text):

    t = normalize(text)

    for cmd in ON_WORDS:
        if t == normalize(cmd):
            return "ON"

    for cmd in OFF_WORDS:
        if t == normalize(cmd):
            return "OFF"

    for cmd in DOOR_OPEN_WORDS:
        if t == normalize(cmd):
            return "DOOR_OPEN"

    for cmd in DOOR_CLOSE_WORDS:
        if t == normalize(cmd):
            return "DOOR_CLOSE"

    return None
