"""AI GIẢ cho demo — đứng thay model khi MODEL_PROVIDER=fake (chưa nối model thật). Guide bước 3.2.

KHÔNG phải AI: một thuật toán tham lam đơn giản làm đúng việc của model ở bước B4 trong agent.py —
chọn và sắp THỨ TỰ các mã điểm chơi / show / bữa trưa, trả cùng định dạng {"thu_tu": [...], "ghi_chu": {...}}.
Lịch nó xếp vẫn đi qua kiem_lich_trinh (B5) và phần trình bày (B6) y như lịch của model thật.
Khi .env có MODEL_PROVIDER thật, agent.py không gọi file này.

Cách xếp:
  1. Show neo: các suất khách muốn xem mà agent.py đã kiểm xem được cùng nhau (yc["show_giu"])
     + Show ONCE nếu khung giờ có và không bị huỷ.
  2. Đi từ cổng lúc giờ bắt đầu. Mỗi bước thử thêm từng điểm / show còn lại; chỉ giữ mục mà thêm vào rồi lịch vẫn
     hợp lệ (vẫn kịp mọi show neo phía sau, không quá ngân sách). Chọn mục có điểm số cao nhất:
       +30 mỗi sở thích khách tự nói ra · +10 hợp trẻ em (đoàn có bé) · +15 show còn diễn
       +15 trong nhà / −15 ngoài trời lúc nắng gắt · −1 mỗi phút đi bộ · −0,5 mỗi phút chờ
  3. Bữa trưa: từ 11:00, nếu vào ăn được ngay (chờ ≤20 phút) thì ưu tiên tuyệt đối, chọn bữa rẻ nhất.
  4. Không còn mục nào thêm được → đi tới show neo kế tiếp; hết show neo → dừng.
"""
from tools import _khung_chong, _kiem, phut

TRUA_TU, TRUA_DEN = 11 * 60, 13 * 60 + 30


def _diem_so(muc, nhan, trong_nha, la_show, yc):
    noi_ro = set(yc.get("so_thich_noi_ro") or [])
    khop = noi_ro & set(nhan)
    diem = 30 * len(khop) + (10 if yc["tre_em"] and "kids" in nhan else 0) + (15 if la_show else 0)
    diem -= muc["di_chuyen"] + 0.5 * muc["cho"]
    ly_do = "khớp sở thích" if khop else ("hợp trẻ em" if yc["tre_em"] and "kids" in nhan else "gần điểm trước, ít chờ")
    if la_show:
        ly_do = "show trong ngày, " + ly_do
    nang = any(k["condition"] == "hot_sun" for k in _khung_chong(yc["ngay"], phut(muc["bat_dau"]), phut(muc["ket_thuc"])))
    if nang:
        diem += 15 if trong_nha else -15
        if trong_nha:
            ly_do = "trong nhà, tránh nắng gắt"
    if not trong_nha and any(not k["outdoor_allowed"] for k in _khung_chong(yc["ngay"], 0, 24 * 60)):
        ly_do += " (trời còn khô)"
    return diem, ly_do


def xep_thu_tu(yc, ung_vien, shows):
    dien = {s["id"]: s for s in shows["shows"] if s["dien"]}
    neo = [m for m in (yc.get("show_giu") or []) if m in dien]
    if "S06" in dien and "S06" not in neo and phut(yc["gio_ket_thuc"]) >= phut(dien["S06"]["ket_thuc"]):
        neo.append("S06")
    neo.sort(key=lambda m: phut(dien[m]["bat_dau"]))
    giu = []
    for m in neo:  # bỏ show neo trùng giờ / không kịp ngay cả khi lịch chỉ có show
        if _kiem(giu + [m], yc)["hop_le"]:
            giu.append(m)
    neo = giu

    # ứng viên = điểm chơi / ăn cả đoàn đi được + show còn diễn (không tính show neo)
    lua_chon = [(a["id"], a["nhan"], a["trong_nha"], "food" in a["nhan"], False, a["phu_phi"]) for a in ung_vien]
    for s in dien.values():
        if s["id"] not in neo:
            nhan = ["show", "kids", "family"] if s["trong_nha"] else ["show", "family"]
            lua_chon.append((s["id"], nhan, s["trong_nha"], False, True, 0))

    can_an = phut(yc["gio_bat_dau"]) <= TRUA_TU and phut(yc["gio_ket_thuc"]) >= TRUA_DEN
    thu_tu, ghi_chu, da_an = [], {}, False
    for _ in range(len(lua_chon) + len(neo)):
        cho_neo = [m for m in neo if m not in thu_tu]
        tot = None
        for ma, nhan, trong_nha, la_an, la_show, phu_phi in lua_chon:
            if ma in thu_tu or (la_an and (da_an or not can_an)):
                continue
            kq = _kiem(thu_tu + [ma] + cho_neo, yc)
            if not kq["hop_le"] or phut(kq["ve_toi_cong"]) > phut(yc["gio_ket_thuc"]):  # phải kịp đi bộ về cổng
                continue
            muc = next(m for m in kq["lich"] if m["id"] == ma)
            if la_an:
                if not (TRUA_TU <= phut(muc["bat_dau"]) <= TRUA_DEN and muc["cho"] <= 20):
                    continue
                diem, ly_do = 1000 - phu_phi / 1000, "ăn trưa, chọn bữa vừa túi tiền"
            else:
                diem, ly_do = _diem_so(muc, nhan, trong_nha, la_show, yc)
            if tot is None or diem > tot[0]:
                tot = (diem, ma, ly_do, la_an)
        if tot is None:
            if not cho_neo:
                break
            thu_tu.append(cho_neo[0])
            ghi_chu[cho_neo[0]] = ("show gia đình ưu tiên" if cho_neo[0] in (yc.get("show_giu") or [])
                                   else "show nổi bật buổi tối")
            continue
        thu_tu.append(tot[1])
        ghi_chu[tot[1]] = tot[2]
        da_an = da_an or tot[3]
    return {"thu_tu": thu_tu, "ghi_chu": ghi_chu}
