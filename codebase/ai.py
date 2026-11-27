"""Nối model — chỗ DUY NHẤT trong bản chạy thử gọi model AI. NHÓM VIẾT phần gọi model thật.

Hợp đồng (giữ nguyên để khung đo được token):
    call_model(system: str, user: str) -> dict với 4 khoá
        "text":       str   chữ model trả về
        "model":      str   tên model đã gọi (để tra giá ở bảng giá model)
        "tokens_in":  int   số token vào, lấy từ trường usage trong phản hồi API — KHÔNG ước lượng
        "tokens_out": int   số token ra, gồm cả token suy luận / suy nghĩ nếu API tính riêng
    @model_call (từ tracing.py) tự ghi mỗi lần gọi vào trace; agent.py gọi call_model bao nhiêu lần
    cũng được, khung tự cộng token.
    Lỗi gọi model (hết lượt, sai key, mất mạng): cứ để exception bay ra — khung ghi lỗi vào cột error.

Chế độ giả (mặc định khi .env chưa có MODEL_PROVIDER, hoặc MODEL_PROVIDER=fake):
    trả một câu giả cố định, model "fake", token 0 — để luồng chạy hết từ trước CP2 (guide bước 3.2).
    Lượt `run.py eval` / `run.py simulate` chạy bằng model giả KHÔNG được tính.

Nối model thật: điền .env (chép từ .env.example), rồi viết nhánh gọi API ở dưới theo docs/connect-model.md
(có ví dụ OpenAI, Claude, model chạy trên máy, và cách nối nhà cung cấp khác). Không dán API key vào file này.
"""
import json
import os
import time
import urllib.error
import urllib.request

from tracing import model_call

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load_env(path=os.path.join(ROOT, ".env")):
    """Đọc file .env (KEY=VALUE mỗi dòng) vào biến môi trường, không ghi đè biến đã có. Khung — không cần sửa."""
    if not os.path.exists(path):
        return
    with open(path, encoding="utf-8-sig") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


load_env()
MODEL_PROVIDER = (os.environ.get("MODEL_PROVIDER") or "fake").strip().lower()
MODEL_NAME = (os.environ.get("MODEL_NAME") or "").strip()
API_KEY = (os.environ.get("API_KEY") or "").strip()


BASE_URL = (os.environ.get("MODEL_BASE_URL") or "").strip().rstrip("/")  # tuỳ chọn: API kiểu OpenAI của hãng khác
THINKING = (os.environ.get("MODEL_THINKING") or "").strip().lower()      # tuỳ chọn (Gemini 3.x): low / medium / high

SHOW_RAW = False  # đổi thành True để in nguyên phản hồi của API khi cần tìm tên trường
THU_LAI = (3, 8)  # HTTP 429 / 500 / 503 (quá tải, hết lượt / phút): chờ 3 giây rồi 8 giây, thử lại tối đa 2 lần


def post_json(url, headers, body, timeout=120):
    """Gửi POST JSON, trả về JSON phản hồi. Chỉ dùng thư viện chuẩn (urllib). Không bao giờ in API key."""
    for lan, cho in enumerate(THU_LAI + (None,)):
        req = urllib.request.Request(
            url, data=json.dumps(body).encode("utf-8"), method="POST",
            headers=dict({"Content-Type": "application/json"}, **headers))
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                data = json.loads(r.read().decode("utf-8"))
            break
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 503) and cho is not None:
                time.sleep(cho)
                continue
            raise RuntimeError("HTTP %d: %s" % (e.code, e.read().decode("utf-8", "replace")[:300]))
    if SHOW_RAW:
        print(json.dumps(data, ensure_ascii=False, indent=2)[:3000])
    return data


def call_openai(system, user, json_mode):
    """OpenAI Chat Completions (hoặc hãng có API kiểu OpenAI khi đặt MODEL_BASE_URL)."""
    url = (BASE_URL or "https://api.openai.com/v1") + "/chat/completions"
    messages = ([{"role": "system", "content": system}] if system else []) + [{"role": "user", "content": user}]
    body = {"model": MODEL_NAME, "messages": messages}
    if json_mode:
        body["response_format"] = {"type": "json_object"}
    data = post_json(url, {"Authorization": "Bearer " + API_KEY}, body)
    u = data["usage"]
    # completion_tokens đã gồm token suy luận (completion_tokens_details.reasoning_tokens là một phần của nó)
    return {"text": data["choices"][0]["message"].get("content") or "",
            "tokens_in": u["prompt_tokens"], "tokens_out": u["completion_tokens"]}


def call_gemini(system, user, json_mode):
    """Google Gemini API (REST generateContent)."""
    url = (BASE_URL or "https://generativelanguage.googleapis.com/v1beta") + "/models/%s:generateContent" % MODEL_NAME
    body = {"contents": [{"role": "user", "parts": [{"text": user}]}]}
    if system:
        body["systemInstruction"] = {"parts": [{"text": system}]}
    cfg = {}
    if json_mode:
        cfg["responseMimeType"] = "application/json"
    if THINKING:  # Gemini 3.x: mức suy nghĩ (vd low / medium / high) — đặt MODEL_THINKING trong .env
        cfg["thinkingConfig"] = {"thinkingLevel": THINKING}
    if cfg:
        body["generationConfig"] = cfg
    data = post_json(url, {"x-goog-api-key": API_KEY}, body)
    cands = data.get("candidates") or []
    parts = (cands[0].get("content") or {}).get("parts", []) if cands else []
    text = "".join(p.get("text", "") for p in parts if not p.get("thought"))
    u = data.get("usageMetadata") or {}
    # token ra = token trả lời + token suy nghĩ (thoughtsTokenCount — Gemini tính tiền riêng nhưng vẫn là token ra)
    return {"text": text, "tokens_in": u.get("promptTokenCount", 0),
            "tokens_out": u.get("candidatesTokenCount", 0) + u.get("thoughtsTokenCount", 0)}


def call_claude(system, user, json_mode):
    data = post_json("https://api.anthropic.com/v1/messages",
                     {"x-api-key": API_KEY, "anthropic-version": "2023-06-01"},
                     {"model": MODEL_NAME, "max_tokens": 2048, "system": system or "",
                      "messages": [{"role": "user", "content": user}]})
    text = "".join(b.get("text", "") for b in data.get("content", []) if b.get("type") == "text")
    u = data["usage"]
    return {"text": text, "tokens_in": u["input_tokens"], "tokens_out": u["output_tokens"]}


def call_ollama(system, user, json_mode):
    messages = ([{"role": "system", "content": system}] if system else []) + [{"role": "user", "content": user}]
    body = {"model": MODEL_NAME, "messages": messages, "stream": False}
    if json_mode:
        body["format"] = "json"
    data = post_json((BASE_URL or "http://localhost:11434") + "/api/chat", {}, body, timeout=300)
    return {"text": data["message"]["content"],
            "tokens_in": data.get("prompt_eval_count", 0), "tokens_out": data.get("eval_count", 0)}


GOI = {"openai": call_openai, "gemini": call_gemini, "google": call_gemini, "anthropic": call_claude,
       "claude": call_claude, "ollama": call_ollama}


@model_call
def call_model(system: str, user: str, json_mode: bool = False) -> dict:
    """json_mode=True: xin API trả đúng JSON (OpenAI response_format, Gemini responseMimeType, Ollama format)."""
    if MODEL_PROVIDER == "fake":
        last = (user.strip().splitlines() or [""])[-1]
        return {"text": "[câu trả lời giả — chưa nối model] " + last[:60], "model": "fake", "tokens_in": 0, "tokens_out": 0}
    if MODEL_PROVIDER not in GOI:
        raise NotImplementedError("MODEL_PROVIDER=%s chưa hỗ trợ — dùng một trong: %s (xem docs/connect-model.md)"
                                  % (MODEL_PROVIDER, ", ".join(sorted(GOI))))
    if not MODEL_NAME or (not API_KEY and MODEL_PROVIDER != "ollama"):
        raise RuntimeError(".env thiếu MODEL_NAME hoặc API_KEY cho MODEL_PROVIDER=%s" % MODEL_PROVIDER)
    r = GOI[MODEL_PROVIDER](system, user, json_mode)
    return {"text": r["text"], "model": MODEL_NAME,
            "tokens_in": int(r["tokens_in"] or 0), "tokens_out": int(r["tokens_out"] or 0)}
