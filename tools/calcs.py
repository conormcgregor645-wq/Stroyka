"""Формулы калькуляторов assets/calc.js на Python — для статей.

Каждая функция повторяет свой калькулятор строка в строку: те же поля формы (строки, как в
адресе калькулятора), то же округление up(x) = ceil(x − 1e−7), те же нормы. Статья считает
по этим функциям, а ссылка «Посчитать» несёт те же значения полей — поэтому цифры статьи и
калькулятора совпадают. Если в calc.js поменялась формула, поменяйте её и здесь: проверка
tools/check_articles.js открывает каждую ссылку статьи и сверяет итог с калькулятором.

ops — проёмы: список (вид "d"/"w", ширина, высота, количество).
"""
import math
from decimal import Decimal, ROUND_HALF_UP


def up(x):
    return math.ceil(x - 1e-7)


def down(x):
    return math.floor(x + 1e-7)


def up1(x):
    return up(x * 10) / 10


def num(v, name, fallback=0):
    """Как num() в calc.js: число из поля, пустое или отрицательное — значение по умолчанию."""
    raw = v.get(name)
    if raw is None:
        return fallback
    try:
        x = float(str(raw).replace(",", "."))
    except ValueError:
        return fallback
    return x if math.isfinite(x) and x >= 0 else fallback


def fmt(n, digits=2):
    """Как fmt() в calc.js (toLocaleString ru-RU): запятая, до digits знаков, разряды — неразрывным пробелом."""
    d = Decimal(repr(float(n))).quantize(Decimal(1).scaleb(-digits), rounding=ROUND_HALF_UP)
    s = format(d, "f")
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    whole, _, frac = s.partition(".")
    neg = whole.startswith("-")
    whole = whole.lstrip("-")
    if len(whole) >= 4:
        whole = f"{int(whole):,}".replace(",", " ")
    return ("-" if neg else "") + whole + ("," + frac if frac else "")


def plural(n, one, few, many):
    n = int(n)
    m10, m100 = n % 10, n % 100
    if m10 == 1 and m100 != 11:
        return one
    if 2 <= m10 <= 4 and not 10 <= m100 < 20:
        return few
    return many


def ops_area(ops):
    return sum(w * h * c for _, w, h, c in ops)


def room(v):
    L, W, H = num(v, "room_l"), num(v, "room_w"), num(v, "room_h")
    return {"L": L, "W": W, "H": H, "floor": L * W, "perimeter": 2 * (L + W)}


def surface_area(v, r, ops):
    walls = max(0, r["perimeter"] * r["H"] - ops_area(ops))
    s = v.get("surface")
    if s == "walls":
        return walls
    if s in ("floor", "ceiling"):
        return r["floor"]
    return walls + r["floor"]


# Блок «Двери и окна» на странице калькулятора: при каком значении поля он виден.
# Скрытый блок калькулятор не учитывает (readOpenings возвращает пустой список).
OPENINGS_SHOWN = {
    "tile": ("surface", ("walls", "both")), "paint": ("surface", ("walls", "both")),
    "plaster": ("surface", ("walls", "both")), "putty": ("surface", ("walls", "both")),
    "insulation": ("surface", ("walls", "one")), "drywall": ("mode", ("walls", "partition")),
    "wallpaper": None, "brick": None,
}


def visible_ops(calc, v, ops):
    if calc not in OPENINGS_SHOWN:
        return []
    rule = OPENINGS_SHOWN[calc]
    if rule and v.get(rule[0]) not in rule[1]:
        return []
    return ops


def tile(v, ops):
    r = room(v)
    area = surface_area(v, r, ops)
    a, b = num(v, "tile_w"), num(v, "tile_h")
    joint, thick = num(v, "joint"), num(v, "thickness", 8)
    reserve = num(v, "reserve") / 100
    per_pack = round(num(v, "per_pack"))
    tile_m2 = (a / 100) * (b / 100)
    count = up((area / tile_m2) * (1 + reserve))
    packs = up(count / per_pack) if per_pack > 0 else 0
    buy_count = packs * per_pack if packs else count
    side = max(a, b)
    glue_per_m2 = 3.5 if side <= 20 else 4.5 if side <= 40 else 6
    glue = up(area * glue_per_m2)
    A, B = a * 10, b * 10
    grout = up1(((A + B) / (A * B)) * thick * joint * 1.6 * area * 1.1) if joint > 0 else 0
    crosses = up(count * 3 / 100) * 100 if joint > 0 else 0
    return {"area": area, "count": count, "packs": packs, "buy_m2": buy_count * tile_m2, "glue_per_m2": glue_per_m2,
            "glue": glue, "glue_bags": up(glue / 25), "grout": grout, "grout_packs": up(grout / 2), "crosses": crosses,
            "big": count}


def wallpaper(v, ops):
    r = room(v)
    roll_w, roll_l = num(v, "roll_w"), num(v, "roll_l")
    rapport = num(v, "rapport") / 100
    match = v.get("match")
    wall_area = max(0, r["perimeter"] * r["H"] - ops_area(ops))
    eff_width = wall_area / r["H"]
    strips = up(eff_width / roll_w)
    strip_len = r["H"] + 0.1
    if rapport > 0 and match != "none":
        strip_len = up(strip_len / rapport) * rapport
        if match == "offset":
            strip_len += rapport / 2
    per_roll = down(roll_l / strip_len)
    rolls = up(strips / per_roll)
    glue = up(rolls * roll_l * roll_w / 25)
    return {"wall_area": wall_area, "strips": strips, "strip_len": strip_len, "per_roll": per_roll,
            "rolls": rolls, "glue": glue, "big": rolls}


def paint(v, ops):
    r = room(v)
    surface = v.get("surface")
    area = surface_area(v, r, ops)
    layers = max(1, round(num(v, "layers", 2)))
    coverage, can = num(v, "coverage"), num(v, "can")
    reserve = num(v, "reserve") / 100
    liters = up1((area * layers / coverage) * (1 + reserve))
    cans = up(liters / can) if can else 0
    primer = up1(area * 0.1)
    tape = up(r["perimeter"] * (2 if surface == "walls" else 1) + sum(2 * (w + h) * c for _, w, h, c in ops))
    return {"area": area, "liters": liters, "cans": cans, "primer": primer, "tape": tape, "big": liters}


def laminate(v, ops=()):
    r = room(v)
    reserve = num(v, "reserve") / 100
    pack = num(v, "pack")
    doors, door_w = round(num(v, "doors")), num(v, "door_w")
    underlay_roll, plinth_len = num(v, "underlay"), num(v, "plinth")
    packs = up((r["floor"] * (1 + reserve)) / pack)
    buy_m2 = packs * pack
    underlay = up((r["floor"] * 1.05) / underlay_roll) if underlay_roll else 0
    plinth_m = max(0, r["perimeter"] - doors * door_w)
    plinths = up((plinth_m * 1.05) / plinth_len) if plinth_len else 0
    return {"floor": r["floor"], "packs": packs, "buy_m2": buy_m2, "underlay": underlay, "plinth_m": plinth_m,
            "plinths": plinths, "big": packs}


def plaster(v, ops):
    r = room(v)
    surface = v.get("surface")
    area = surface_area(v, r, ops)
    rate, thick, bag = num(v, "mix"), num(v, "thickness"), num(v, "bag")
    reserve = num(v, "reserve") / 100
    kg = up1(area * thick * rate * (1 + reserve))
    bags = up(kg / bag)
    beacons = 0
    if surface != "ceiling":
        def per_wall(length):
            return up(length / 1.5) + 1 if length else 0
        beacons += 2 * (per_wall(r["L"]) + per_wall(r["W"])) * up(r["H"] / 3)
    if surface != "walls":
        beacons += (up(r["W"] / 1.5) + 1) * up(r["L"] / 3)
    return {"area": area, "kg": kg, "bags": bags, "beacons": beacons, "primer": up1(area * 0.15), "big": bags}


def putty(v, ops):
    r = room(v)
    area = surface_area(v, r, ops)
    ts, rs, tf, rf = num(v, "start_mm"), num(v, "start_rate"), num(v, "finish_mm"), num(v, "finish_rate")
    bs, bf = num(v, "start_bag"), num(v, "finish_bag")
    reserve = num(v, "reserve") / 100
    start = up1(area * ts * rs * (1 + reserve)) if ts else 0
    finish = up1(area * tf * rf * (1 + reserve)) if tf else 0
    total = round((start + finish) * 10) / 10
    return {"area": area, "start": start, "finish": finish, "total": total,
            "start_bags": up(start / bs) if start else 0, "finish_bags": up(finish / bf) if finish else 0,
            "primer": up1(area * 0.1 * ((1 if ts else 0) + (1 if tf else 0))), "sandpaper": up(area / 10), "big": total}


def drywall(v, ops):
    r = room(v)
    mode = v.get("mode")
    sheet, step, plen = num(v, "sheet"), num(v, "step"), num(v, "profile_len")
    layers = max(1, round(num(v, "layers", 1)))
    reserve = num(v, "reserve") / 100
    part_l = num(v, "part_l")

    def hangers(length):
        return max(1, up(length / 1) - 1)
    sides, hang = 1, 0
    if mode == "ceiling":
        area = r["floor"]
        members = max(1, up(r["W"] / step) - 1)
        member_pieces = members * up(r["L"] / plen)
        guide_m = r["perimeter"]
        hang = members * hangers(r["L"])
    elif mode == "partition":
        area = max(0, part_l * r["H"] - ops_area(ops))
        sides = 2
        members = up(part_l / step) + 1
        member_pieces = members * up(r["H"] / plen)
        guide_m = 2 * part_l
    else:
        area = max(0, r["perimeter"] * r["H"] - ops_area(ops))
        members = 2 * (up(r["L"] / step) + 1) + 2 * (up(r["W"] / step) + 1)
        member_pieces = members * up(r["H"] / plen)
        guide_m = 2 * r["perimeter"]
        hang = members * hangers(r["H"])
    cladding = area * sides
    sheets = up(cladding * layers * (1 + reserve) / sheet)
    screws = up(cladding * layers * (25 if mode == "ceiling" else 20))
    return {"cladding": cladding, "sheets": sheets, "members": members, "member_pieces": member_pieces,
            "guide_m": guide_m, "guide_pieces": up(guide_m / plen), "hang": hang, "screws": screws,
            "bugs": hang * 2 + members * 4, "dowels": up(guide_m / 0.5) + hang * 2,
            "tape": up(cladding * 1.2), "filler": up1(cladding * 0.35), "big": sheets}


def insulation(v, ops):
    r = room(v)
    surface = v.get("surface")
    area = max(0, r["L"] * r["H"] - ops_area(ops)) if surface == "one" else surface_area(v, r, ops)
    total, bl, bw, bt = num(v, "total_mm"), num(v, "board_l"), num(v, "board_w"), num(v, "board_t")
    per_pack = round(num(v, "per_pack"))
    reserve = num(v, "reserve") / 100
    layers = up(total / bt)
    board_m2 = (bl / 1000) * (bw / 1000)
    boards = up(area * layers * (1 + reserve) / board_m2)
    packs = up(boards / per_pack) if per_pack else 0
    return {"area": area, "layers": layers, "boards": boards, "packs": packs, "volume": area * layers * bt / 1000,
            "film": up(area * 1.1), "dowels": up(area * 6) if surface in ("walls", "one") else 0,
            "big": packs if packs else boards}


def screed(v, ops=()):
    r = room(v)
    thick = num(v, "thickness")
    reserve = num(v, "reserve") / 100
    volume = r["floor"] * thick / 1000
    out = {"floor": r["floor"], "volume": volume, "tape": up(r["perimeter"] * 1.05)}
    if v.get("mix") == "diy":
        parts = num(v, "ratio", 3)
        vv = volume * (1 + reserve)
        cement = up(vv * 1.3 / (1 + parts) * 1300)
        out.update(cement=cement, cement_bags=up(cement / 50), sand=up(vv * 1.3 * parts / (1 + parts) * 100) / 100,
                   fiber=up1(vv * 0.9), big=up(cement / 50))
    else:
        rate, bag = num(v, "rate"), num(v, "bag")
        kg = up1(r["floor"] * thick * rate * (1 + reserve))
        out.update(rate_m2=rate * thick, kg=kg, bags=up(kg / bag), big=up(kg / bag))
    return out


def selflevel(v, ops=()):
    r = room(v)
    area = num(v, "area") if v.get("area_mode") == "area" else r["floor"]
    t_min, t_max = num(v, "min_mm"), num(v, "max_mm")
    rate = num(v, "rate") if v.get("mixtype") == "custom" else 1.6
    bag = num(v, "bag")
    reserve = num(v, "reserve") / 100
    avg = (t_min + t_max) / 2
    kg = up(area * avg * rate * (1 + reserve) * 100) / 100
    return {"area": area, "avg": avg, "rate_m2": rate * avg, "kg": kg, "bags": up(kg / bag),
            "primer": up1(area * 0.15), "big": up(kg / bag)}


BRICK_DEPTH = {"0.5": 0.12, "1": 0.25, "1.5": 0.38, "2": 0.51}


def brick(v, ops):
    r = room(v)
    h = num(v, "brick") / 1000
    k = num(v, "wall")
    j = num(v, "joint") / 1000
    reserve = num(v, "reserve") / 100
    length = r["L"] if v.get("mode") == "one" else r["perimeter"]
    area = max(0, length * r["H"] - ops_area(ops))
    key = ("%g" % k)
    depth = BRICK_DEPTH.get(key, k * 0.25)
    per_m2 = 2 * k / ((0.25 + j) * (h + j))
    net = area * per_m2
    bricks = up(net * (1 + reserve))
    mortar = max(0, area * depth - net * 0.25 * 0.12 * h) * (1 + reserve)
    return {"area": area, "per_m2": per_m2, "volume": area * depth, "bricks": bricks,
            "mortar_m3": up(mortar * 100) / 100, "cement": up(mortar * 1.3 / 5 * 1300),
            "sand": up(mortar * 1.3 * 4 / 5 * 100) / 100, "big": bricks}


CALCULATORS = {"tile": tile, "wallpaper": wallpaper, "paint": paint, "laminate": laminate, "plaster": plaster,
               "putty": putty, "drywall": drywall, "insulation": insulation, "screed": screed,
               "selflevel": selflevel, "brick": brick}
