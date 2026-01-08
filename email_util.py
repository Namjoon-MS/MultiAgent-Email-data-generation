import json, re
from autogen_agentchat.agents import AssistantAgent
from datetime import datetime, timezone

def parse_persona_array(raw_content: str):
    """
    raw_content: LLM이 반환한 문자열 (예: "'[ { ... }, { ... } ]'")
    return: List[Dict]  # 각 사람이 하나의 dict element
    """
    # 1) 가장 바깥쪽 리스트 리터럴만 추출: 첫 '['부터 매칭
    m = re.search(r"\[.*\]", raw_content, flags=re.DOTALL)
    if not m:
        raise ValueError("No top-level JSON array found in LLM output.")

    # 2) JSON 파싱
    arr_str = m.group(0)
    try:
        arr = json.loads(arr_str)
    except json.JSONDecodeError as e:
        # 흔한 문제: 역슬래시/이스케이프가 과도하거나, 따옴표가 이중으로 감싸짐
        # 필요하면 정규화(예: 따옴표 스트립, 이스케이프 제거) 시도
        raise ValueError(f"JSON parse error: {e}\nPayload snippet:\n{arr_str[:500]}")

    # 3) 형식 검증: 각 element가 dict이고 필수 키 포함
    required = {"name", "role", "email", "system_prompt"}
    for i, item in enumerate(arr):
        if not isinstance(item, dict):
            raise TypeError(f"Item {i} is not a dict. Got: {type(item)}")
        missing = required - set(item.keys())
        if missing:
            raise KeyError(f"Item {i} missing keys: {missing}")
    return arr

def instantiate_email_agents(personas, model_client):
    agents = {}
    for p in personas:
        agents[p["role"]] = AssistantAgent(
            name=p["name"].lower().replace(" ", "_"),
            model_client=model_client,
            system_message=p["system_prompt"]
        )
    return agents

def update_history_with_agent_output(state: dict, decision: dict, email_body: str) -> dict:
    """
    state: {
        "history": [...],
        "scenario": "string",
        ...
    }
    decision: orchestrator output JSON (next_role, to/cc/forward, intent, etc.)
    email_body: agent (PM/CEO ...)가 생성한 BODY ONLY 텍스트

    return: updated thread dict for next loop (headers/last_text/last_ts 포함)
    """
    # 1) 타임스탬프 (UTC ISO8601)
    ts = datetime.now(timezone.utc).isoformat(timespec="seconds")

    # 2) 간단한 제목 (실제 앱에서는 Renderer가 더 정교하게 처리)
    subject = state.get("subject") or f"{state.get('scenario', 'Thread')}: {decision.get('intent','update').title()}"

    # 3) 새 턴(이메일) 기록용 객체
    turn = {
        "from": decision["next_role"],     # 역할명(또는 사람 이메일로 교체해도 OK)
        "from_email": None,                # 필요 시 person lookup으로 채우기
        "to": decision.get("to", []),
        "cc": decision.get("cc", []),
        "forward": decision.get("forward"),
        "subject": subject,
        "body": email_body,                # BODY ONLY (헤더/서명은 Renderer에서 표준화)
        "timestamp": ts,
        "intent": decision.get("intent", "reply"),
        "notes": decision.get("notes", "")
    }

    # 4) history에 append
    state.setdefault("history", []).append(turn)

    # 5) 다음 루프를 위한 thread 헤더/요약 갱신
    thread = {
        "headers": {"Subject": subject},
        "last_text": email_body.splitlines()[0][:300] if email_body else "",  # 첫 줄 요약
        "last_ts": ts
    }
    return thread

def safe_json(text: str) -> dict:
    """모델 응답을 JSON으로 파싱, 실패하면 주어진 폴백 반환"""
    return json.loads(text)

def role_to_email_map(state: dict) -> dict:
    """state['agents']로부터 역할→이메일 매핑 생성(선택)"""
    mapping = {}
    for a in state.get("agents", []):
        mapping[a["role"]] = a["email"]
    return mapping


def format_email_thread(history):
    # Sort by timestamp
    sorted_history = sorted(history, key=lambda x: x['timestamp'])
    
    thread = []
    for idx, email in enumerate(sorted_history, start=1):
        formatted_email = (
            f"--- Email {idx} ---\n"
            f"From: {email['from']}\n"
            f"To: {', '.join(email['to'])}\n"
            f"CC: {', '.join(email['cc']) if email['cc'] else 'None'}\n"
            f"Subject: {email['subject']}\n"
            f"Timestamp: {email['timestamp']}\n\n"
            f"{email['body']}\n"
        )
        thread.append(formatted_email)
    
    return "\n".join(thread)
