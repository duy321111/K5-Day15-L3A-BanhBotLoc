"""Giao diện web infographic cho bản chạy thử — Nhóm BanhBotLoc (VinWonders Phú Quốc).

Chạy bằng: python run.py   (tự mở trình duyệt tại http://127.0.0.1:8765)
Chạy CLI cũ: python codebase/app.py --cli

Chỉ dùng thư viện chuẩn Python 3.10+ (http.server, json, csv, threading, webbrowser).
Không sửa hợp đồng answer(text) -> {"output": str} nên `eval` và `simulate` giữ nguyên 100%.
"""
import argparse
import csv
import datetime
import glob
import inspect
import json
import os
import re
import socket
import subprocess
import sys
import threading
import time
import urllib.parse
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

for _stream in (sys.stdout, sys.stderr, sys.stdin):
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

CODEBASE_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(CODEBASE_DIR)
UI_DIR = os.path.join(CODEBASE_DIR, "ui")

if CODEBASE_DIR not in sys.path:
    sys.path.insert(0, CODEBASE_DIR)
EVAL_DIR = os.path.join(ROOT_DIR, "eval")
if EVAL_DIR not in sys.path:
    sys.path.insert(0, EVAL_DIR)

_AGENT_LOCK = threading.Lock()
_SESSION_HISTORY = []
_AGENT_MOD = None
_TRACING_MOD = None
_AI_MOD = None
_TOOLS_MOD = None
_LOAD_ERROR = None


def _where(e):
    import traceback
    path = getattr(e, "filename", None) or (
        traceback.extract_tb(e.__traceback__)[-1].filename if e.__traceback__ else ""
    )
    if not path:
        return "codebase/"
    p = os.path.abspath(path)
    return os.path.relpath(p, ROOT_DIR).replace(os.sep, "/") if p.startswith(ROOT_DIR) else path


def _load_codebase():
    global _AGENT_MOD, _TRACING_MOD, _AI_MOD, _TOOLS_MOD, _LOAD_ERROR
    try:
        import ai as ai_mod
        import agent as agent_mod
        import tools as tools_mod
        import tracing as tracing_mod
        _AI_MOD = ai_mod
        _AGENT_MOD = agent_mod
        _TOOLS_MOD = tools_mod
        _TRACING_MOD = tracing_mod
        _LOAD_ERROR = None
    except Exception as e:
        _LOAD_ERROR = "Không nạp được codebase/ — lỗi ở %s: %s: %s" % (
            _where(e), type(e).__name__, e
        )


def _read_text(path):
    if not os.path.exists(path):
        return ""
    try:
        with open(path, encoding="utf-8-sig") as f:
            return f.read()
    except Exception:
        return ""


def _read_json(path):
    if not os.path.exists(path):
        return None
    try:
        with open(path, encoding="utf-8-sig") as f:
            return json.load(f)
    except Exception:
        return None


def _read_csv_rows(path):
    if not os.path.exists(path):
        return []
    try:
        with open(path, encoding="utf-8-sig", newline="") as f:
            lines = [ln for ln in f if ln.strip().strip(",;").strip()]
        if not lines:
            return []
        return [dict(r) for r in csv.DictReader(lines)]
    except Exception:
        return []


def _load_yaml_safe(path):
    if not os.path.exists(path):
        return None
    try:
        import run_eval as ev
        return ev.load_yaml(path)
    except Exception:
        return None


def _parse_teams():
    text = _read_text(os.path.join(ROOT_DIR, "TEAMS.md"))
    info = {"team_name": "BanhBotLoc", "class_name": "L3A", "track": "C", "repo": "", "members": []}
    if not text:
        return info
    for key, pat in {
        "team_name": r"(?m)^-\s*Tên nhóm:\s*(.+)",
        "class_name": r"(?m)^-\s*Lớp:\s*(.+)",
        "track": r"(?m)^-\s*Track:\s*(.+)",
        "repo": r"(?m)^-\s*Link repo:\s*(.+)",
    }.items():
        m = re.search(pat, text)
        if m:
            val = m.group(1).strip()
            info[key] = "" if val.replace("_", "").strip() == "" else val
    for line in text.splitlines():
        line = line.strip()
        if line.startswith("|") and line.endswith("|"):
            cols = [c.strip() for c in line.strip("|").split("|")]
            if len(cols) >= 5 and cols[0].isdigit():
                info["members"].append({
                    "stt": cols[0],
                    "name": "" if cols[1].replace("_", "").strip() == "" else cols[1],
                    "code": "" if cols[2].replace("_", "").strip() == "" else cols[2],
                    "role": cols[3],
                    "task": "" if cols[4].replace("_", "").strip() == "" else cols[4],
                })
    return info


def _parse_canvas():
    text = _read_text(os.path.join(ROOT_DIR, "canvas.md"))
    rows = []
    if not text:
        return rows
    for line in text.splitlines():
        line = line.strip()
        if line.startswith("|") and line.endswith("|"):
            cols = [c.strip() for c in line.strip("|").split("|")]
            if len(cols) >= 3 and (cols[0].isdigit() or cols[0] == "—"):
                label = re.sub(r"\*\*(.+?)\*\*", r"\1", cols[1])
                val = cols[2].strip()
                rows.append({
                    "num": cols[0], "label": label, "value": val,
                    "filled": bool(val and val != "____"),
                })
    return rows


def _get_registered_tools():
    tools = []
    if _TRACING_MOD is None:
        return tools
    for name, fn in getattr(_TRACING_MOD, "TOOLS", {}).items():
        doc = inspect.getdoc(fn) or ""
        try:
            sig = str(inspect.signature(fn))
        except Exception:
            sig = "()"
        tools.append({
            "name": name, "signature": name + sig, "doc": doc,
            "is_example": "ví dụ" in doc.lower() or "example" in name.lower(),
        })
    return tools


def _get_park_data():
    ddir = os.path.join(ROOT_DIR, "data")
    return {
        "park_info": _read_json(os.path.join(ddir, "park_info.json")) or {},
        "attractions": _read_json(os.path.join(ddir, "attractions.json")) or [],
        "shows": _read_json(os.path.join(ddir, "shows.json")) or [],
        "weather": _read_json(os.path.join(ddir, "weather.json")) or {},
        "travel_times": _read_json(os.path.join(ddir, "travel_times.json")) or {},
    }


def _get_prices_config():
    cfg = _load_yaml_safe(os.path.join(ROOT_DIR, "cost", "personas.yaml"))
    return cfg if isinstance(cfg, dict) else {}


def _estimate_cost(tokens_in, tokens_out, model_name=""):
    cfg = _get_prices_config()
    prices = cfg.get("prices") or []
    chosen = None
    for p in prices:
        if isinstance(p, dict) and p.get("model") and model_name and p["model"].lower() in model_name.lower():
            chosen = p
            break
    if chosen is None and prices and isinstance(prices[0], dict):
        chosen = prices[0]
    if not chosen:
        return {"usd": 0.0, "model_ref": "—", "vnd": None}
    in_price = float(chosen.get("input") or 0)
    out_price = float(chosen.get("output") or 0)
    usd = (tokens_in / 1_000_000.0) * in_price + (tokens_out / 1_000_000.0) * out_price
    usd_to_vnd = cfg.get("usd_to_vnd") or {}
    rate = usd_to_vnd.get("rate") if isinstance(usd_to_vnd, dict) else None
    vnd = round(usd * float(rate), 2) if rate else None
    return {"usd": round(usd, 6), "model_ref": str(chosen.get("model") or "—"), "vnd": vnd}


def _list_eval_runs():
    files = sorted(glob.glob(os.path.join(ROOT_DIR, "eval", "run-*.csv")), key=os.path.getmtime, reverse=True)
    runs = []
    pass_yes = {"1", "x", "dat", "đạt", "true", "pass"}
    pass_no = {"0", "khong", "không", "false", "fail"}
    for path in files:
        fname = os.path.basename(path)
        rows = _read_csv_rows(path)
        total = len(rows)
        passed = failed = errors = tokens_in = tokens_out = 0
        latencies = []
        models = set()
        for r in rows:
            p_raw = (r.get("pass") or "").strip().lower()
            if p_raw in pass_yes:
                passed += 1
            elif p_raw in pass_no:
                failed += 1
            if (r.get("error") or "").strip():
                errors += 1
            try:
                tokens_in += int(float(r.get("tokens_in") or 0))
            except Exception:
                pass
            try:
                tokens_out += int(float(r.get("tokens_out") or 0))
            except Exception:
                pass
            try:
                latencies.append(float(r.get("latency_s") or 0))
            except Exception:
                pass
            if (r.get("model") or "").strip():
                models.add(r["model"].strip())
        graded = passed + failed
        runs.append({
            "file": fname, "total": total, "passed": passed, "failed": failed,
            "ungraded": total - graded,
            "pass_rate": round((passed / graded) * 100, 1) if graded else None,
            "errors": errors, "tokens_in": tokens_in, "tokens_out": tokens_out,
            "avg_latency": round(sum(latencies) / len(latencies), 3) if latencies else 0.0,
            "models": sorted(models),
            "mtime": datetime.datetime.fromtimestamp(os.path.getmtime(path)).strftime("%H:%M %d/%m"),
        })
    return runs


def _list_sim_runs():
    files = sorted(glob.glob(os.path.join(ROOT_DIR, "cost", "simulate-*.csv")), key=os.path.getmtime, reverse=True)
    runs = []
    for path in files:
        fname = os.path.basename(path)
        rows = _read_csv_rows(path)
        tokens_in = tokens_out = 0
        latencies = []
        for r in rows:
            try:
                tokens_in += int(float(r.get("tokens_in") or 0))
                tokens_out += int(float(r.get("tokens_out") or 0))
                latencies.append(float(r.get("latency_s") or 0))
            except Exception:
                pass
        runs.append({
            "file": fname, "sessions": len(rows), "tokens_in": tokens_in, "tokens_out": tokens_out,
            "avg_tokens_in": round(tokens_in / len(rows), 1) if rows else 0,
            "avg_tokens_out": round(tokens_out / len(rows), 1) if rows else 0,
            "avg_latency": round(sum(latencies) / len(latencies), 3) if latencies else 0,
            "mtime": datetime.datetime.fromtimestamp(os.path.getmtime(path)).strftime("%H:%M %d/%m"),
        })
    return runs


def _list_traces():
    tdir = os.path.join(ROOT_DIR, "traces")
    if not os.path.isdir(tdir):
        return []
    files = sorted(glob.glob(os.path.join(tdir, "*.jsonl")), key=os.path.getmtime, reverse=True)
    out = []
    for p in files:
        count = 0
        try:
            with open(p, encoding="utf-8-sig") as f:
                count = sum(1 for ln in f if ln.strip())
        except Exception:
            pass
        out.append({
            "file": os.path.basename(p), "events": count,
            "mtime": datetime.datetime.fromtimestamp(os.path.getmtime(p)).strftime("%H:%M %d/%m"),
        })
    return out


def _get_benchmark_summary():
    rows = _read_csv_rows(os.path.join(ROOT_DIR, "eval", "benchmark.csv"))
    by_type = {"thuong": 0, "kho": 0, "tu_choi": 0}
    samples = []
    for r in rows:
        t = (r.get("type") or "").strip()
        by_type[t] = by_type.get(t, 0) + 1
        samples.append({
            "id": r.get("id", ""), "input": r.get("input", ""),
            "expected": r.get("expected", ""), "type": t, "source": r.get("source", ""),
        })
    return {"total": len(rows), "by_type": by_type, "samples": samples[:30]}


def _build_readiness(teams, canvas, bench, metrics, eval_runs, sim_runs):
    provider = getattr(_AI_MOD, "MODEL_PROVIDER", "fake") if _AI_MOD else "fake"
    filled_canvas = sum(1 for r in canvas if r["filled"])
    valid_metrics = [
        m for m in (metrics or [])
        if isinstance(m, dict) and m.get("name") and not str(m.get("name")).startswith("<")
    ]
    checks = [
        {"id": "teams", "label": "TEAMS.md điền đủ nhóm & track", "cp": "CP1",
         "done": bool(teams["team_name"] and teams["track"] and any(m["name"] for m in teams["members"]))},
        {"id": "canvas", "label": "Canvas 7 dòng hoàn chỉnh", "cp": "CP1",
         "done": filled_canvas >= 7, "detail": "%d/7 dòng" % filled_canvas},
        {"id": "bench10", "label": "Bộ câu thử ≥10 câu (CP2)", "cp": "CP2",
         "done": bench["total"] >= 10, "detail": "%d câu" % bench["total"]},
        {"id": "metrics", "label": "Metric spec ≥3 tiêu chí", "cp": "CP2",
         "done": len(valid_metrics) >= 3, "detail": "%d metric" % len(valid_metrics)},
        {"id": "real_model", "label": "Nối model AI thật (.env)", "cp": "CP3",
         "done": provider != "fake", "detail": provider},
        {"id": "bench20", "label": "Bộ câu thử ≥20 câu (≥5 khó, ≥2 từ chối)", "cp": "CP3",
         "done": bench["total"] >= 20 and bench["by_type"].get("kho", 0) >= 5 and bench["by_type"].get("tu_choi", 0) >= 2,
         "detail": "%d câu · %d khó · %d từ chối" % (
             bench["total"], bench["by_type"].get("kho", 0), bench["by_type"].get("tu_choi", 0))},
        {"id": "eval_run", "label": "Đã chạy đánh giá (eval/run-*.csv)", "cp": "CP3",
         "done": len(eval_runs) > 0, "detail": "%d lượt" % len(eval_runs)},
        {"id": "sim_run", "label": "Đã mô phỏng chi phí (cost/simulate-*.csv)", "cp": "CP4",
         "done": len(sim_runs) > 0, "detail": "%d lượt" % len(sim_runs)},
    ]
    done_count = sum(1 for c in checks if c["done"])
    return {
        "checks": checks, "done": done_count, "total": len(checks),
        "percent": round((done_count / len(checks)) * 100),
    }


def _compute_session_stats():
    n = len(_SESSION_HISTORY)
    if not n:
        return {
            "turns": 0, "tokens_in": 0, "tokens_out": 0, "model_calls": 0,
            "tool_calls": 0, "avg_latency_s": 0.0, "total_cost_usd": 0.0, "errors": 0,
        }
    return {
        "turns": n,
        "tokens_in": sum(h["summary"]["tokens_in"] for h in _SESSION_HISTORY),
        "tokens_out": sum(h["summary"]["tokens_out"] for h in _SESSION_HISTORY),
        "model_calls": sum(h["summary"]["model_calls"] for h in _SESSION_HISTORY),
        "tool_calls": sum(h["summary"]["tool_calls"] for h in _SESSION_HISTORY),
        "avg_latency_s": round(sum(h["total_latency_s"] for h in _SESSION_HISTORY) / n, 3),
        "total_cost_usd": round(sum(h["est_cost"]["usd"] for h in _SESSION_HISTORY), 6),
        "errors": sum(1 for h in _SESSION_HISTORY if h.get("error")),
    }


def _build_overview():
    teams = _parse_teams()
    canvas = _parse_canvas()
    bench = _get_benchmark_summary()
    metric_raw = _load_yaml_safe(os.path.join(ROOT_DIR, "eval", "metric_spec.yaml")) or {}
    metrics = metric_raw.get("metrics") if isinstance(metric_raw, dict) else []
    eval_runs = _list_eval_runs()
    sim_runs = _list_sim_runs()
    traces = _list_traces()
    cost_cfg = _get_prices_config()
    tools = _get_registered_tools()
    provider = getattr(_AI_MOD, "MODEL_PROVIDER", "fake") if _AI_MOD else "fake"
    model_name = getattr(_AI_MOD, "MODEL_NAME", "") if _AI_MOD else ""

    return {
        "load_error": _LOAD_ERROR,
        "runtime": {
            "provider": provider,
            "model": model_name or ("fake" if provider == "fake" else "chưa đặt MODEL_NAME"),
            "is_fake": provider == "fake",
            "python": "%d.%d.%d" % sys.version_info[:3],
        },
        "teams": teams,
        "canvas": canvas,
        "tools": tools,
        "park": _get_park_data(),
        "benchmark": bench,
        "metrics": metrics or [],
        "eval_runs": eval_runs,
        "sim_runs": sim_runs,
        "cost_config": cost_cfg,
        "traces": traces,
        "readiness": _build_readiness(teams, canvas, bench, metrics, eval_runs, sim_runs),
        "session_stats": _compute_session_stats(),
    }


def _extract_structured_trip(text, output_text):
    """Tái dựng cấu trúc lịch trình + chi phí + thời tiết cho Infographic từ output và tools._kiem (không đổi agent.py)."""
    if not _AGENT_MOD or not _TOOLS_MOD or not output_text:
        return None
    try:
        yc = _AGENT_MOD.doc_yeu_cau(text)
        # Trích các mã A01..A99, S01..S99 theo dòng thời gian "HH:MM–HH:MM ... [A01]" hoặc "HH:MM–HH:MM A01 ..."
        codes = []
        for line in output_text.splitlines():
            m = re.search(r"\b\d{2}:\d{2}\s*[–-]\s*\d{2}:\d{2}\b.*?\b([AS]\d{2})\b", line)
            if m and m.group(1) not in codes:
                codes.append(m.group(1))
        if not codes:
            return None
        kq = _TOOLS_MOD._kiem(codes, yc)
        tt = _TOOLS_MOD._thoi_tiet(yc.get("ngay")) if yc.get("ngay") else None
        dc = _TOOLS_MOD.diem_choi()
        ds = _TOOLS_MOD.danh_sach_show()
        n_adults = yc.get("nguoi_lon", 0) + yc.get("nguoi_gia", 0)
        n_kids = len(yc.get("tre_em") or [])
        n_total = n_adults + n_kids
        enriched_lich = []
        for item in kq["lich"]:
            stop = dict(item)
            ma = item["id"]
            if item["loai"] == "show" and ma in ds:
                s = ds[ma]
                stop["category"] = "show"
                stop["duration_min"] = _TOOLS_MOD.phut(item["ket_thuc"]) - _TOOLS_MOD.phut(item["bat_dau"])
                stop["estimated_cost_vnd"] = (s.get("vip_fee_vnd", 0) * n_total) if yc.get("vip") else 0
                stop["notes"] = s.get("notes") or ("Có mặt trước %d phút." % s.get("arrive_early_min", 15))
            elif ma in dc:
                a = dc[ma]
                tags = a.get("tags") or []
                is_food = "food" in tags
                stop["category"] = "food" if is_food else "play"
                stop["duration_min"] = _TOOLS_MOD.phut(item["ket_thuc"]) - _TOOLS_MOD.phut(item["bat_dau"])
                fee = a.get("extra_fee_vnd") or 0
                if fee and is_food:
                    stop["estimated_cost_vnd"] = fee * n_adults + (a.get("extra_fee_child_vnd", fee) * n_kids)
                else:
                    stop["estimated_cost_vnd"] = fee * n_total
                stop["notes"] = a.get("notes") or ""
            else:
                stop["category"] = "play"
                stop["duration_min"] = _TOOLS_MOD.phut(item["ket_thuc"]) - _TOOLS_MOD.phut(item["bat_dau"])
                stop["estimated_cost_vnd"] = 0
                stop["notes"] = ""
            enriched_lich.append(stop)
        total_min = _TOOLS_MOD.phut(kq["ve_toi_cong"]) - _TOOLS_MOD.phut(yc.get("gio_bat_dau") or "09:00")
        return {
            "ngay": yc.get("ngay"),
            "gio_bat_dau": yc.get("gio_bat_dau"),
            "gio_ket_thuc": yc.get("gio_ket_thuc"),
            "ngan_sach": yc.get("ngan_sach"),
            "doan": _AGENT_MOD.mo_ta_doan(yc),
            "xe_dien": yc.get("xe_dien", False),
            "hop_le": kq["hop_le"],
            "lich": enriched_lich,
            "chi_phi": kq["chi_phi"],
            "ve_toi_cong": kq["ve_toi_cong"],
            "total_duration_min": max(0, total_min),
            "canh_bao": kq["canh_bao"],
            "thoi_tiet": tt,
        }
    except Exception:
        return None


def _detect_workflow_stage(events, output_text, trip):
    notes = " ".join(e.get("text", "") for e in events if e.get("kind") == "note")
    if "dừng B1" in notes:
        return {"stage": 1, "label": "Dừng ở B1 · Chặn ngoài phạm vi"}
    if "dừng B2" in notes:
        return {"stage": 2, "label": "Dừng ở B2 · Hỏi lại thông tin thiếu"}
    if "dừng B3" in notes:
        return {"stage": 3, "label": "Dừng ở B3 · Chưa có dữ liệu / Bất khả thi"}
    if "dừng B5" in notes:
        return {"stage": 5, "label": "Dừng ở B5 · Hết lượt sửa ràng buộc"}
    if trip:
        return {"stage": 6, "label": "Hoàn tất B1 → B6 · Lịch trình hợp lệ"}
    return {"stage": 6, "label": "Hoàn tất xử lý"}


def _handle_chat(text):
    if _LOAD_ERROR:
        return 500, {"error": _LOAD_ERROR}
    text = (text or "").strip()
    if not text:
        return 400, {"error": "Vui lòng nhập yêu cầu xếp lịch."}

    with _AGENT_LOCK:
        t0 = time.perf_counter()
        _TRACING_MOD.begin("web")
        err_msg = None
        output_text = ""
        try:
            raw = _AGENT_MOD.answer(text)
            output_text = raw.get("output", "") if isinstance(raw, dict) else str(raw)
        except NotImplementedError as e:
            err_msg = "Chưa nối model: %s" % e
        except Exception as e:
            err_msg = "%s: %s" % (type(e).__name__, e)
        summary, events = _TRACING_MOD.end()
        elapsed = round(time.perf_counter() - t0, 3)

    model_label = ", ".join(summary["models"]) or (
        getattr(_AI_MOD, "MODEL_NAME", "") or getattr(_AI_MOD, "MODEL_PROVIDER", "fake")
    )
    est_cost = _estimate_cost(summary["tokens_in"], summary["tokens_out"], model_label)
    trip = _extract_structured_trip(text, output_text) if not err_msg else None
    wf = _detect_workflow_stage(events, output_text, trip)

    record = {
        "id": len(_SESSION_HISTORY) + 1,
        "timestamp": datetime.datetime.now().strftime("%H:%M:%S"),
        "input": text,
        "output": output_text,
        "error": err_msg,
        "summary": summary,
        "events": events,
        "total_latency_s": elapsed,
        "est_cost": est_cost,
        "trip": trip,
        "workflow": wf,
    }
    _SESSION_HISTORY.append(record)
    return 200, {"record": record, "session_stats": _compute_session_stats()}


def _handle_run_action(action):
    allowed = {
        "check": [sys.executable, "run.py", "check"],
        "eval_fake": [sys.executable, "run.py", "eval", "--fake"],
        "eval_try": [sys.executable, "run.py", "eval", "--try", "3"],
        "sim_try": [sys.executable, "run.py", "simulate", "--try", "5"],
    }
    cmd = allowed.get(action)
    if not cmd:
        return 400, {"error": "Hành động không hợp lệ: %s" % action}
    env = dict(os.environ)
    env["PYTHONIOENCODING"] = "utf-8"
    try:
        proc = subprocess.run(
            cmd, cwd=ROOT_DIR, env=env, capture_output=True, text=True,
            encoding="utf-8", errors="replace", timeout=90
        )
        return 200, {
            "action": action, "returncode": proc.returncode,
            "stdout": proc.stdout, "stderr": proc.stderr,
        }
    except subprocess.TimeoutExpired:
        return 504, {"error": "Lệnh chạy quá 90 giây nên đã dừng."}
    except Exception as e:
        return 500, {"error": str(e)}


class DashboardHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        return

    def _send_json(self, status, payload):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _send_html(self, path):
        if not os.path.exists(path):
            self.send_error(404, "UI file not found")
            return
        with open(path, "rb") as f:
            data = f.read()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def _read_json_body(self):
        length = int(self.headers.get("Content-Length") or 0)
        if length <= 0:
            return {}
        return json.loads(self.rfile.read(length).decode("utf-8"))

    def _send_static(self, fname):
        safe_name = os.path.basename(fname)
        fpath = os.path.join(UI_DIR, safe_name)
        if not os.path.isfile(fpath):
            self.send_error(404, "Asset not found")
            return
        ext = os.path.splitext(safe_name)[1].lower()
        ctype = {
            ".css": "text/css; charset=utf-8",
            ".js": "application/javascript; charset=utf-8",
            ".html": "text/html; charset=utf-8",
            ".svg": "image/svg+xml",
            ".jpg": "image/jpeg",
            ".jpeg": "image/jpeg",
            ".png": "image/png",
            ".webp": "image/webp",
        }.get(ext, "application/octet-stream")
        with open(fpath, "rb") as f:
            data = f.read()
        self.send_response(200)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path
        qs = urllib.parse.parse_qs(parsed.query)

        if path in ("/", "/index.html"):
            return self._send_html(os.path.join(UI_DIR, "index.html"))
        if path.startswith("/assets/"):
            return self._send_static(path[len("/assets/"):])
        if path == "/api/overview":
            return self._send_json(200, _build_overview())
        if path == "/api/history":
            return self._send_json(200, {"history": _SESSION_HISTORY, "session_stats": _compute_session_stats()})
        if path == "/api/eval":
            fname = os.path.basename((qs.get("file") or [""])[0])
            if fname and fname.endswith(".csv"):
                return self._send_json(200, {"file": fname, "rows": _read_csv_rows(os.path.join(ROOT_DIR, "eval", fname))})
            return self._send_json(200, {"file": "benchmark.csv", "rows": _read_csv_rows(os.path.join(ROOT_DIR, "eval", "benchmark.csv"))})
        if path == "/api/trace":
            fname = os.path.basename((qs.get("file") or [""])[0])
            fpath = os.path.join(ROOT_DIR, "traces", fname)
            events = []
            if fname and os.path.exists(fpath):
                with open(fpath, encoding="utf-8-sig") as f:
                    for line in f:
                        if line.strip():
                            try:
                                events.append(json.loads(line))
                            except Exception:
                                pass
            return self._send_json(200, {"file": fname, "events": events[:300]})
        self.send_error(404, "Not found")

    def do_POST(self):
        path = urllib.parse.urlparse(self.path).path
        try:
            body = self._read_json_body()
        except Exception:
            return self._send_json(400, {"error": "JSON không hợp lệ."})

        if path == "/api/chat":
            status, data = _handle_chat(body.get("text", ""))
            return self._send_json(status, data)
        if path == "/api/history/clear":
            _SESSION_HISTORY.clear()
            return self._send_json(200, {"ok": True, "session_stats": _compute_session_stats()})
        if path == "/api/run-action":
            status, data = _handle_run_action(body.get("action", ""))
            return self._send_json(status, data)
        self.send_error(404, "Not found")


def _find_free_port(preferred=8765):
    for port in [preferred] + list(range(preferred + 1, preferred + 20)):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            try:
                s.bind(("127.0.0.1", port))
                return port
            except OSError:
                continue
    return 0


def run_cli() -> int:
    _load_codebase()
    if _LOAD_ERROR:
        print(_LOAD_ERROR)
        print("Sửa lỗi rồi chạy lại. Cách nối model: docs/connect-model.md")
        return 1
    print("Bản chạy thử (CLI) — gõ đầu vào rồi Enter. Thoát: Ctrl+C (hoặc Enter 2 lần với dòng trống).")
    blank = 0
    while True:
        try:
            text = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return 0
        if not text:
            blank += 1
            if blank >= 2:
                return 0
            continue
        blank = 0
        _TRACING_MOD.begin("app")
        try:
            result = _AGENT_MOD.answer(text)
        except NotImplementedError as e:
            _TRACING_MOD.end()
            print("Chưa nối model: %s" % e)
            return 1
        except Exception as e:
            _TRACING_MOD.end()
            print("[lỗi] %s: %s" % (type(e).__name__, e))
            continue
        s, _ = _TRACING_MOD.end()
        print(result.get("output", "") if isinstance(result, dict) else result)
        print("   (model: %s · gọi model %d lần · công cụ %d lần · token vào %d / ra %d)"
              % (", ".join(s["models"]) or "—", s["model_calls"], s["tool_calls"], s["tokens_in"], s["tokens_out"]))


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="VinWonders Phú Quốc AI Planner — Nhóm BanhBotLoc")
    parser.add_argument("--cli", action="store_true", help="Chạy giao diện dòng lệnh cũ")
    parser.add_argument("--port", type=int, default=8765, help="Cổng web (mặc định 8765)")
    parser.add_argument("--no-open", action="store_true", help="Không tự mở trình duyệt")
    args = parser.parse_args(argv)

    if args.cli:
        return run_cli()

    _load_codebase()
    port = _find_free_port(args.port)
    server = ThreadingHTTPServer(("127.0.0.1", port), DashboardHandler)
    url = "http://127.0.0.1:%d" % server.server_address[1]

    provider = getattr(_AI_MOD, "MODEL_PROVIDER", "fake") if _AI_MOD else "fake"
    print("=" * 68)
    print("  🎢 VINWONDERS PHÚ QUỐC AI PLANNER — NHÓM BANHBOTLOC (TRACK C)")
    print("  Địa chỉ : %s" % url)
    print("  Model   : %s" % (getattr(_AI_MOD, "MODEL_NAME", "") or provider))
    if _LOAD_ERROR:
        print("  Cảnh báo: %s" % _LOAD_ERROR)
    print("  Nhấn Ctrl+C để dừng máy chủ. (Thêm --cli để dùng dòng lệnh cũ)")
    print("=" * 68)

    if not args.no_open:
        threading.Timer(0.6, lambda: webbrowser.open(url)).start()

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nĐã dừng máy chủ giao diện.")
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
