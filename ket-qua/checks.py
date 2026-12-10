"""Flag cuboids for review using a local VF point cloud and a snapshot CSV."""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import sys

import numpy as np

FIELDS = "frame,id,class,x,y,z,l,w,h,yaw,occluded".split(",")
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}


class Context:
    def __init__(self, points, boxes):
        self.points = points
        self.boxes = boxes

    def footprint(self, box):
        dx = self.points[:, 0] - box["x"]
        dy = self.points[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in_box(self, box):
        u, v = self.footprint(box)
        z = self.points[:, 2]
        return self.points[(u <= box["l"] / 2) & (v <= box["w"] / 2)
                           & (abs(z - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = self.points[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def size_range(self, cls):
        return tuple((low * 0.85, high * 1.15) for low, high in SIZES[cls])

    def neighbors(self, box, radius):
        return [other for other in self.boxes if other["id"] != box["id"]
                and math.hypot(other["x"] - box["x"], other["y"] - box["y"]) <= radius]


def rule_day(box, ctx):
    ground = ctx.ground_z(box)
    bottom = box["z"] - box["h"] / 2
    return ["E2"] if ground is not None and abs(bottom - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = ctx.size_range(box["cls"])
    return ["E3"] if any(not low <= box[axis] <= high
                          for axis, (low, high) in zip(("l", "w", "h"), bounds)) else []


def rule_pts(box, ctx):
    # Few points are a reason to inspect E6, including when a real object is occluded.
    return ["E6"] if len(ctx.points_in_box(box)) < 5 else []


# ---------------------------------------------------------------------------
# Luật mới của nhóm Shrimp (TB). Hàm phụ không bắt đầu bằng "rule_" để
# script_eval.py không coi chúng là luật.
# ---------------------------------------------------------------------------

VEHICLES = {"Car", "Truck", "Bus"}
# Tỷ lệ điểm sát ngoài mép / điểm trong hộp để gắn cờ E7. Thử trên dữ liệu tự tạo:
# hộp xe 4,4 m dời 0,8 m theo chiều dài cho tỷ lệ ~0,17; hộp đúng ~0. Chỉnh sau khi đo vòng 1.
E7_RATIO = 0.10


def _local(points, box):
    """Tọa độ điểm trong hệ của hộp: u dọc chiều dài (hướng đầu), v dọc chiều rộng."""
    dx = points[:, 0] - box["x"]
    dy = points[:, 1] - box["y"]
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    return c * dx + s * dy, -s * dx + c * dy


def _inside(points, box):
    u, v = _local(points, box)
    return ((abs(u) <= box["l"] / 2) & (abs(v) <= box["w"] / 2)
            & (abs(points[:, 2] - box["z"]) <= box["h"] / 2))


def _object_points(box, ctx, margin):
    """Điểm của vật quanh hộp: trong khung nới thêm `margin` mét, cao hơn mặt đường 0,25 m,
    bỏ các điểm đã thuộc hộp khác. Trả về (u, v, points)."""
    u, v = _local(ctx.points, box)
    z = ctx.points[:, 2]
    ground = ctx.ground_z(box)
    floor = ground if ground is not None else box["z"] - box["h"] / 2
    mask = ((abs(u) <= box["l"] / 2 + margin) & (abs(v) <= box["w"] / 2 + margin)
            & (z > floor + 0.25) & (z <= box["z"] + box["h"] / 2 + 0.2))
    for other in ctx.neighbors(box, 20):
        mask &= ~_inside(ctx.points, other)
    return u[mask], v[mask], ctx.points[mask]


def _angle_diff(a, b):
    """Độ lệch hai góc, trong [0, pi]."""
    return abs((a - b + math.pi) % (2 * math.pi) - math.pi)


def _axis_diff(a, b):
    """Độ lệch hai trục không phân biệt đầu/đuôi, trong [0, pi/2]."""
    return abs((a - b + math.pi / 2) % math.pi - math.pi / 2)


def _corners(box):
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    l, w = box["l"] / 2, box["w"] / 2
    return [(box["x"] + c * du - s * dv, box["y"] + s * du + c * dv)
            for du, dv in ((l, w), (-l, w), (-l, -w), (l, -w))]


def _clip(subject, clip):
    """Cắt đa giác lồi `subject` bởi đa giác lồi `clip` (Sutherland–Hodgman, ngược chiều kim đồng hồ)."""
    out = subject
    for i in range(len(clip)):
        (ax, ay), (bx, by) = clip[i], clip[(i + 1) % len(clip)]
        side = lambda p: (bx - ax) * (p[1] - ay) - (by - ay) * (p[0] - ax)
        inp, out = out, []
        for j in range(len(inp)):
            p, q = inp[j], inp[(j + 1) % len(inp)]
            sp, sq = side(p), side(q)
            if sp >= 0:
                out.append(p)
            if (sp >= 0) != (sq >= 0):
                t = sp / (sp - sq)
                out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
        if not out:
            return []
    return out


def _area(poly):
    return abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2)
                   in zip(poly, poly[1:] + poly[:1]))) / 2 if len(poly) >= 3 else 0.0


def _bev_iou(a, b):
    inter = _area(_clip(_corners(a), _corners(b)))
    union = a["l"] * a["w"] + b["l"] * b["w"] - inter
    return inter / union if union > 0 else 0.0


def rule_lop(box, ctx):
    """E4 · Lớp không khớp kích thước theo ranh giới [R-RL-1] của guideline v0 (dung sai 10%)."""
    cls, l, w, h = box["cls"], box["l"], box["w"], box["h"]
    wrong = ((cls == "Car" and (l > 5.3 * 1.1 or h > 2.1 * 1.1))
             or (cls == "Truck" and l <= 5.3 and w <= 2.1 and h <= 2.1 * 0.95)
             or (cls == "Bus" and l < 10.0 * 0.9)
             or (cls == "Pedestrian" and max(l, w) > 1.2)
             or (cls == "Cyclist" and max(l, w) < 1.0))
    return ["E4"] if wrong else []


def rule_lech(box, ctx):
    """E7 · Hộp cắt cụm điểm: nhiều điểm của vật nằm sát ngoài mép hộp (trong vành 0,6 m).
    Che khuất chỉ làm mất điểm chứ không sinh điểm ngoài hộp, nên luật không báo nhầm khi chỉ thấy một mặt."""
    margin = 0.3 if box["cls"] == "Pedestrian" else 0.6
    u, v, _ = _object_points(box, ctx, margin)
    inside = (abs(u) <= box["l"] / 2) & (abs(v) <= box["w"] / 2)
    n_in, n_out = int(inside.sum()), int((~inside).sum())
    return ["E7"] if n_out >= 10 and n_out > E7_RATIO * max(n_in, 1) else []


def rule_truc(box, ctx):
    """E1 lệch hướng · Yaw lệch trục chính của cụm điểm > 30°.
    Chỉ xét khi cụm đủ dài (thấy được chiều dài xe), tránh báo nhầm khi chỉ thấy mặt trước/sau.
    Không bắt được ngược đầu 180° (trục điểm không có chiều)."""
    if box["cls"] not in VEHICLES | {"Cyclist"} or box["l"] < 1.5 * box["w"]:
        return []
    _, _, pts = _object_points(box, ctx, 0.5)
    if len(pts) < 30:
        return []
    xy = pts[:, :2] - pts[:, :2].mean(axis=0)
    vals, vecs = np.linalg.eigh(np.cov(xy.T))
    if vals[1] < 4 * max(vals[0], 1e-9):
        return []  # cụm tròn hoặc hình chữ L: trục không rõ
    major = vecs[:, 1]
    proj = xy @ major
    if np.percentile(proj, 98) - np.percentile(proj, 2) < 0.6 * box["l"]:
        return []  # chỉ thấy một mặt ngắn của xe
    axis = math.atan2(major[1], major[0])
    return ["E1"] if math.degrees(_axis_diff(box["yaw"], axis)) > 30 else []


def rule_nguoc(box, ctx):
    """E1 ngược đầu · Xe ngược chiều với ≥ 2 xe cùng làn (song song, lệch ngang ≤ 1,5 m, trong 15 m)
    trong khi các xe đó cùng chiều với nhau. Ưu tiên precision: xe ngược chiều ở làn bên không bị gắn cờ."""
    if box["cls"] not in VEHICLES:
        return []
    lane = []
    for other in ctx.neighbors(box, 15):
        if other["cls"] not in VEHICLES or math.degrees(_axis_diff(box["yaw"], other["yaw"])) > 20:
            continue
        dx, dy = box["x"] - other["x"], box["y"] - other["y"]
        lateral = abs(-math.sin(other["yaw"]) * dx + math.cos(other["yaw"]) * dy)
        if lateral <= 1.5:
            lane.append(math.degrees(_angle_diff(box["yaw"], other["yaw"])))
    return ["E1"] if len(lane) >= 2 and all(d > 150 for d in lane) else []


def rule_trung(box, ctx):
    """E6 hộp trùng · Hai hộp chồng nhau BEV-IoU > 0,3. Chỉ gắn cờ hộp có ít điểm hơn
    (bằng nhau thì hộp có ID lớn hơn theo chuỗi) để không đếm một lỗi hai lần."""
    mine = None
    for other in ctx.neighbors(box, 20):
        if _bev_iou(box, other) <= 0.3:
            continue
        if mine is None:
            mine = int(_inside(ctx.points, box).sum())
        theirs = int(_inside(ctx.points, other).sum())
        if (mine, other["id"]) < (theirs, box["id"]):
            return ["E6"]
    return []


def load_snapshot(path):
    boxes = {}
    seen = set()
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not set(FIELDS) <= set(reader.fieldnames or ()):
            raise ValueError(f"{path}: thiếu cột snapshot")
        for row in reader:
            f, ident = row["frame"], row["id"]
            key = f, ident
            box = {k: float(row[k]) for k in ("x", "y", "z", "l", "w", "h", "yaw")}
            if (key in seen or not ident or row["class"] not in SIZES
                    or not all(map(math.isfinite, box.values()))
                    or min(box["l"], box["w"], box["h"]) <= 0
                    or row["occluded"] not in {"0", "1"}):
                raise ValueError(f"{path}:{reader.line_num}: hộp không hợp lệ hoặc trùng ID")
            seen.add(key)
            if math.hypot(box["x"], box["y"]) <= 50:
                boxes.setdefault(f, []).append(dict(box, frame=f, id=ident, cls=row["class"],
                                                    occluded=row["occluded"] == "1"))
    return boxes


def load_points(data_dir, frame):
    match = re.fullmatch(r"s(\d{2})f(\d{2})", frame)
    if match is None:
        raise ValueError(f"Frame không hợp lệ: {frame}")
    seq, idx = match.groups()
    files = sorted((data_dir / f"sequence_{seq}" / "lidar").glob("*.bin"))
    if int(idx) >= len(files):
        raise ValueError(f"Không tìm thấy BIN VF cho {frame}")
    path = files[int(idx)]
    if not path.stat().st_size or path.stat().st_size % 16:
        raise ValueError(f"{path}: kích thước BIN không hợp lệ")
    return np.fromfile(path, dtype="<f4").reshape(-1, 4)


def compare_flags(flags, boxes, audit):
    """Quick check on one snapshot. Only meaningful when the audit errors still exist in it;
    on a K2 snapshot they were already fixed, so recall would be near zero by construction."""
    comparable = {(box["frame"], box["id"]) for frame in boxes.values() for box in frame}
    with audit.open(newline="", encoding="utf-8-sig") as handle:
        rows = csv.DictReader(handle)
        if not {"frame", "box_id", "ma_loi"} <= set(rows.fieldnames or ()):
            raise ValueError("Nhật ký thiếu frame, box_id hoặc ma_loi")
        keys = {(r["frame"], r["box_id"], r["ma_loi"]) for r in rows if r["ma_loi"]}
    observed = {key for key in keys if key[:2] in comparable}
    raised = {(f, ident, code) for f, ident, code, _ in flags}
    hits = len(observed & raised)
    return {"khop": hits, "audit_so_duoc": len(observed), "audit_ngoai_mau": len(keys - observed),
            "co_duy_nhat": len(raised), "recall": hits / len(observed) if observed else None,
            "precision": hits / len(raised) if raised else None}


def write_flags(handle, flags):
    writer = csv.writer(handle, lineterminator="\n")
    writer.writerow(("frame", "box_id", "ma_loi", "luat"))
    writer.writerows(flags)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--data-vf", type=Path, required=True)
    parser.add_argument("--audit", type=Path,
                        help="Chỉ để thử nhanh trên MỘT snapshot chưa sửa. Recall/precision cho báo cáo: "
                             "dùng scripts/script_eval.py (chạy trên snapshot T và K1, không phải K2)")
    parser.add_argument("--out", type=Path, help="Ghi cờ CSV UTF-8 trực tiếp vào tệp")
    args = parser.parse_args()
    rules = [(f"R_{name[5:].upper()}", rule) for name, rule in globals().items()
             if name.startswith("rule_") and callable(rule)]
    try:
        boxes = load_snapshot(args.snapshot)
        flags = []
        for frame, rows in boxes.items():
            ctx = Context(load_points(args.data_vf, frame), rows)
            for box in rows:
                for label, rule in rules:
                    flags.extend((frame, box["id"], code, label) for code in rule(box, ctx))
        summary = {"cuboid": sum(map(len, boxes.values())), "co": len(flags)}
        if args.audit:
            summary.update(compare_flags(flags, boxes, args.audit))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{exc}\n")
    if args.out:
        with args.out.open("w", encoding="utf-8", newline="") as handle:
            write_flags(handle, flags)
    else:
        write_flags(sys.stdout, flags)
    print(json.dumps(summary, ensure_ascii=False), file=sys.stderr)


if __name__ == "__main__":
    main()
