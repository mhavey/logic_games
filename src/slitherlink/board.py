from PIL import Image, ImageDraw, ImageFont
import os
import copy

EXAMPLE_GAME = """
dn,d3,d3,d3,dn
--,--,--,--,--
dn,d2,d0,dn,d2
--,--,--,--,--
d2,d3,dn,dn,d1
--,--,--,--,--
d2,dn,d1,dn,d2
--,--,--,--,--
dn,dn,dn,d1,dn
--,--,--,--,--
"""

MOVE_3_ZIGZAG="3 zig zag"
MOVE_0="zero"
MOVE_ILLEGAL_PATH="illegal path"
MOVE_FOLLOW_PATH="follow the path"
MOVE_UNIQUENESS="maintain uniqueness"
MOVE_ISLAND="illegal path, creates island"
MOVE_EVEN_ENDS="leave even ends in region"


N, S, E, W = 'N', 'S', 'E', 'W'
_DIR = {N: (-1, 0), S: (1, 0), E: (0, 1), W: (0, -1)}

_CELL = 90
_HDR = 80
_PAD = 30
_BORDER_M = 24
_BORDER_R = 14
_BORDER_W = 3
_S = 2

_BG = (250, 248, 243, 255)
_BORDER_CLR = (60, 60, 60)
_DOT_CLR = (30, 30, 30)
_NUM_CLR = (30, 30, 30)
_LINE_CLR = (40, 40, 40)
_HL_CLR = (90, 185, 70)
_X_CLR = (200, 60, 60)
_HDR_CLR = (120, 120, 120)
_MC_CLR = (50, 50, 50)
_MX_CLR = (200, 60, 60)


def _parse_cell_row(s):
    groups = s.split(',')
    clues = []
    vedges = []
    for gi, group in enumerate(groups):
        if gi > 0:
            vedges.append('-')
        pos = 0
        first_in_group = True
        while pos + 1 < len(group):
            prefix = group[pos]
            clue = group[pos + 1]
            if gi == 0 and first_in_group:
                vedges.append('-' if prefix in ('d', '-') else prefix)
            clues.append(clue)
            pos += 2
            first_in_group = False
            if pos < len(group):
                edge_ch = group[pos]
                vedges.append('-' if edge_ch in ('d', '-') else edge_ch)
                pos += 1
    vedges.append('-')
    return clues, vedges


def create_game_from_string(s):
    lines = [l.strip() for l in s.strip().splitlines() if l.strip()]
    grid = []
    vedges = []
    hedges = []
    for i, line in enumerate(lines):
        if i % 2 == 0:
            clues, ve = _parse_cell_row(line)
            grid.append(clues)
            vedges.append(ve)
        else:
            entries = [e.strip() for e in line.split(',')]
            hedges.append(['-' if e[0] in ('d', '-') else e[0] for e in entries])
    rows = len(grid)
    cols = len(grid[0]) if grid else 0
    while len(hedges) < rows + 1:
        hedges.insert(0, ['-'] * cols)
    return {'rows': rows, 'cols': cols, 'grid': grid,
            'hedges': hedges, 'vedges': vedges}


def map_move(game, r, c, dir, symbol):
    dr, dc = _DIR[dir]
    return [r, c, r + dr, c + dc, symbol]


def strip_moves(arr):
    return [[a[0], a[1], a[2], a[3]] for a in arr]


def apply_move(game, r1, c1, r2, c2, symbol):
    result = copy.deepcopy(game)
    if r1 == r2:
        c_min = min(c1, c2)
        result['hedges'][r1 - 1][c_min - 1] = symbol
    elif c1 == c2:
        r_min = min(r1, r2)
        result['vedges'][r_min - 1][c1 - 1] = symbol
    return result


def apply_moves(game, arr, followthrough=True):
    result = copy.deepcopy(game)
    for r1, c1, r2, c2, symbol in arr:
        if r1 == r2:
            c_min = min(c1, c2)
            result['hedges'][r1 - 1][c_min - 1] = symbol
        elif c1 == c2:
            r_min = min(r1, r2)
            result['vedges'][r_min - 1][c1 - 1] = symbol
    if followthrough and any(a[4] == 'l' for a in arr):
        for r1, c1, r2, c2, symbol in build_illegal_path_list(result):
            if r1 == r2:
                c_min = min(c1, c2)
                result['hedges'][r1 - 1][c_min - 1] = symbol
            elif c1 == c2:
                r_min = min(r1, r2)
                result['vedges'][r_min - 1][c1 - 1] = symbol
    return result


def build_illegal_path_list(game):
    rows = game['rows']
    cols = game['cols']
    hedges = game['hedges']
    vedges = game['vedges']
    result = set()
    for R in range(1, rows + 2):
        for C in range(1, cols + 2):
            adj = []
            if C > 1:
                adj.append((hedges[R - 1][C - 2], R, C - 1, R, C))
            if C <= cols:
                adj.append((hedges[R - 1][C - 1], R, C, R, C + 1))
            if R > 1:
                adj.append((vedges[R - 2][C - 1], R - 1, C, R, C))
            if R <= rows:
                adj.append((vedges[R - 1][C - 1], R, C, R + 1, C))
            line_count = sum(1 for val, *_ in adj if val == 'l')
            unset_count = sum(1 for val, *_ in adj if val == '-')
            if line_count >= 2 or line_count + unset_count < 2:
                for val, r1, c1, r2, c2 in adj:
                    if val == '-':
                        result.add((r1, c1, r2, c2))
    return [[r1, c1, r2, c2, 'x'] for r1, c1, r2, c2 in sorted(result)]


def _font(sz):
    for p in ['/System/Library/Fonts/Helvetica.ttc',
              '/System/Library/Fonts/HelveticaNeue.ttc',
              '/Library/Fonts/Arial.ttf',
              '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf']:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, sz)
            except (IOError, OSError):
                continue
    return ImageFont.load_default(size=sz)


def _draw_mark_check(d, cx, cy, sz):
    w = max(2, sz // 4)
    pts = [(cx - sz * 0.4, cy),
           (cx - sz * 0.05, cy + sz * 0.45),
           (cx + sz * 0.5, cy - sz * 0.35)]
    d.line(pts, fill=_MC_CLR, width=w, joint='curve')


def _draw_mark_x(d, cx, cy, sz):
    clr = (255, 100, 0)
    r = int(sz * 1.3)
    bw = max(2, sz // 5)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=clr, width=bw)
    s = int(sz * 0.7)
    w = max(3, sz // 4)
    d.line([cx - s, cy - s, cx + s, cy + s], fill=clr, width=w)
    d.line([cx - s, cy + s, cx + s, cy - s], fill=clr, width=w)


def draw(game, checkmarks=None, errors=None, output='slitherlink.png',
         move_name=None, highlights=None):
    if checkmarks is None:
        checkmarks = []
    if errors is None:
        errors = []
    if highlights is None:
        highlights = []

    SS = _S
    rows = game['rows']
    cols = game['cols']
    grid = game['grid']
    hedges = game['hedges']
    vedges = game['vedges']

    cs = _CELL * SS
    hdr = _HDR * SS
    pad = _PAD * SS
    bm = _BORDER_M * SS
    cap_h = int(50 * SS) if move_name else 0

    gx = hdr + pad
    gy = hdr + pad
    iw = cols * cs + 2 * bm + hdr + pad
    ih = rows * cs + 2 * bm + hdr + pad + cap_h

    img = Image.new('RGBA', (iw, ih), _BG)
    d = ImageDraw.Draw(img)

    br = _BORDER_R * SS
    bw = _BORDER_W * SS
    d.rounded_rectangle(
        [gx - bm, gy - bm, gx + cols * cs + bm, gy + rows * cs + bm],
        radius=br, outline=_BORDER_CLR, width=bw)

    hf = _font(int(36 * SS))
    for c in range(cols + 1):
        d.text((gx + c * cs, pad + hdr // 2), str(c + 1),
               fill=_HDR_CLR, anchor='mm', font=hf)
    for r in range(rows + 1):
        d.text((pad + hdr // 2, gy + r * cs), str(r + 1),
               fill=_HDR_CLR, anchor='mm', font=hf)

    hl_set = set()
    for h in highlights:
        r1, c1, r2, c2 = h
        hl_set.add((min(r1, r2), min(c1, c2), max(r1, r2), max(c1, c2)))

    line_w = max(6, int(8 * SS))
    for r in range(rows + 1):
        for c in range(cols):
            if hedges[r][c] == 'l':
                x1 = gx + c * cs
                y = gy + r * cs
                x2 = gx + (c + 1) * cs
                is_hl = (r + 1, c + 1, r + 1, c + 2) in hl_set
                d.line([x1, y, x2, y],
                       fill=_HL_CLR if is_hl else _LINE_CLR, width=line_w)

    for r in range(rows):
        for c in range(cols + 1):
            if vedges[r][c] == 'l':
                x = gx + c * cs
                y1 = gy + r * cs
                y2 = gy + (r + 1) * cs
                is_hl = (r + 1, c + 1, r + 2, c + 1) in hl_set
                d.line([x, y1, x, y2],
                       fill=_HL_CLR if is_hl else _LINE_CLR, width=line_w)

    dot_r = max(3, int(5 * SS))
    for r in range(rows + 1):
        for c in range(cols + 1):
            cx = gx + c * cs
            cy = gy + r * cs
            d.ellipse([cx - dot_r, cy - dot_r, cx + dot_r, cy + dot_r],
                      fill=_DOT_CLR)

    nf = _font(int(42 * SS))
    for r in range(rows):
        for c in range(cols):
            clue = grid[r][c]
            if clue != 'n':
                cx = gx + (c + 0.5) * cs
                cy = gy + (r + 0.5) * cs
                d.text((cx, cy), clue, fill=_NUM_CLR, anchor='mm', font=nf)

    xs = int(10 * SS)
    xw = max(2, int(3 * SS))
    for r in range(rows + 1):
        for c in range(cols):
            if hedges[r][c] == 'x':
                mx = gx + (c + 0.5) * cs
                my = gy + r * cs
                d.line([mx - xs, my - xs, mx + xs, my + xs],
                       fill=_X_CLR, width=xw)
                d.line([mx - xs, my + xs, mx + xs, my - xs],
                       fill=_X_CLR, width=xw)

    for r in range(rows):
        for c in range(cols + 1):
            if vedges[r][c] == 'x':
                mx = gx + c * cs
                my = gy + (r + 0.5) * cs
                d.line([mx - xs, my - xs, mx + xs, my + xs],
                       fill=_X_CLR, width=xw)
                d.line([mx - xs, my + xs, mx + xs, my - xs],
                       fill=_X_CLR, width=xw)

    ms = cs // 7
    for seg in checkmarks:
        r1, c1, r2, c2 = seg
        mx = gx + ((c1 - 1) + (c2 - 1)) * cs // 2 + int(cs * 0.22)
        my = gy + ((r1 - 1) + (r2 - 1)) * cs // 2 - int(cs * 0.22)
        _draw_mark_check(d, mx, my, ms)
    for seg in errors:
        r1, c1, r2, c2 = seg
        mx = gx + ((c1 - 1) + (c2 - 1)) * cs // 2 + int(cs * 0.22)
        my = gy + ((r1 - 1) + (r2 - 1)) * cs // 2 - int(cs * 0.22)
        _draw_mark_x(d, mx, my, ms)

    if move_name:
        cf = _font(int(30 * SS))
        d.text((iw // 2, ih - cap_h // 2), move_name,
               fill=(80, 80, 80), anchor='mm', font=cf)

    out = img.resize((iw // SS, ih // SS), Image.LANCZOS)
    out.save(output)
    return output
