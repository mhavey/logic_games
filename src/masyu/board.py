from PIL import Image, ImageDraw, ImageFont
import os
import copy

EXAMPLE_GAME = """
d,d,b,d,d,d
-,-,l,-,-,-
d,d,d,d,dld
-,-,l,-,-,l
d,w,b,w,d,w
-,-,x,-,-,l
d,d,b,d,d,d
l,-,l,-,-,l
w,d,w,d,d,d
l,-,l,l,-,l
blwld,dlwlb
"""

MOVE_BLACK_STEM="black stem"
MOVE_WHITE_PASS="white pass"
MOVE_WHITE_TURN="white turn"
MOVE_ILLEGAL_PATH="illegal path"
MOVE_FOLLOW_PATH="follow the path"
MOVE_UNIQUENESS="maintain uniqueness"
MOVE_WHITE_TRIO="white trio"
MOVE_ISLAND="illegal path, creates island"
MOVE_EVEN_ENDS="leave even ends in region"

_CELL = 150
_HDR = 100
_PAD = 30
_S = 2

_BG = (255, 255, 255, 255)
_DOT_CLR = (130, 130, 130)
_BLACK_CLR = (30, 30, 30)
_WHITE_FILL = (255, 255, 255)
_WHITE_BORDER = (30, 30, 30)
_LINE_CLR = (40, 40, 40)
_HL_CLR = (90, 185, 70)
_X_CLR = (200, 60, 60)
_HDR_CLR = (120, 120, 120)
_MC_CLR = (50, 50, 50)
_MX_CLR = (200, 60, 60)


def _parse_vertex_row(s):
    groups = s.split(',')
    vertices = []
    hedges = []
    for i, group in enumerate(groups):
        if i > 0:
            hedges.append('-')
        for j, ch in enumerate(group):
            if j % 2 == 0:
                vertices.append(ch)
            else:
                hedges.append(ch)
    return vertices, hedges


def create_game_from_string(s):
    lines = [l.strip() for l in s.strip().splitlines() if l.strip()]
    grid = []
    hedges = []
    vedges = []
    for i, line in enumerate(lines):
        if i % 2 == 0:
            vertices, he = _parse_vertex_row(line)
            grid.append(vertices)
            hedges.append(he)
        else:
            vedges.append([v.strip() for v in line.split(',')])
    return {'size': len(grid), 'grid': grid, 'hedges': hedges, 'vedges': vedges}



N, S, E, W = 'N', 'S', 'E', 'W'

_DIR = {N: (-1, 0), S: (1, 0), E: (0, 1), W: (0, -1)}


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
    size = game['size']
    hedges = game['hedges']
    vedges = game['vedges']
    result = set()
    for R in range(1, size + 1):
        for C in range(1, size + 1):
            adj = []
            if C > 1:
                adj.append((hedges[R - 1][C - 2], R, C - 1, R, C))
            if C < size:
                adj.append((hedges[R - 1][C - 1], R, C, R, C + 1))
            if R > 1:
                adj.append((vedges[R - 2][C - 1], R - 1, C, R, C))
            if R < size:
                adj.append((vedges[R - 1][C - 1], R, C, R + 1, C))
            line_count = sum(1 for val, *_ in adj if val == 'l')
            if line_count >= 2:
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


def draw(game, checkmarks=None, errors=None, output='masyu.png',
         move_name=None, highlights=None):
    if checkmarks is None:
        checkmarks = []
    if errors is None:
        errors = []
    if highlights is None:
        highlights = []

    S = _S
    size = game['size']
    grid = game['grid']
    hedges = game['hedges']
    vedges = game['vedges']

    cs = _CELL * S
    hdr = _HDR * S
    pad = _PAD * S
    cap_h = int(50 * S) if move_name else 0

    gx = hdr + pad
    gy = hdr + pad
    iw = cs * (size - 1) + 2 * (hdr + pad)
    ih = cs * (size - 1) + 2 * (hdr + pad) + cap_h

    img = Image.new('RGBA', (iw, ih), _BG)
    d = ImageDraw.Draw(img)

    hf = _font(int(40 * S))
    for c in range(size):
        d.text((gx + c * cs, pad + hdr // 2), str(c + 1),
               fill=_HDR_CLR, anchor='mm', font=hf)
    for r in range(size):
        d.text((pad + hdr // 2, gy + r * cs), str(r + 1),
               fill=_HDR_CLR, anchor='mm', font=hf)

    hl_set = set()
    for h in highlights:
        r1, c1, r2, c2 = h
        hl_set.add((min(r1, r2), min(c1, c2), max(r1, r2), max(c1, c2)))

    dot_r = max(2, int(4 * S))
    for r in range(size):
        for c in range(size):
            if grid[r][c] == 'd':
                cx, cy = gx + c * cs, gy + r * cs
                d.ellipse([cx - dot_r, cy - dot_r, cx + dot_r, cy + dot_r],
                          fill=_DOT_CLR)

    line_w = max(6, int(10 * S))
    for r in range(size):
        for c in range(size - 1):
            if hedges[r][c] == 'l':
                x1, y = gx + c * cs, gy + r * cs
                x2 = gx + (c + 1) * cs
                is_hl = (r + 1, c + 1, r + 1, c + 2) in hl_set
                d.line([x1, y, x2, y],
                       fill=_HL_CLR if is_hl else _LINE_CLR, width=line_w)

    for r in range(size - 1):
        for c in range(size):
            if vedges[r][c] == 'l':
                x, y1 = gx + c * cs, gy + r * cs
                y2 = gy + (r + 1) * cs
                is_hl = (r + 1, c + 1, r + 2, c + 1) in hl_set
                d.line([x, y1, x, y2],
                       fill=_HL_CLR if is_hl else _LINE_CLR, width=line_w)

    xs = int(14 * S)
    xw = max(3, int(4 * S))
    for r in range(size):
        for c in range(size - 1):
            if hedges[r][c] == 'x':
                mx = gx + c * cs + cs // 2
                my = gy + r * cs
                d.line([mx - xs, my - xs, mx + xs, my + xs],
                       fill=_X_CLR, width=xw)
                d.line([mx - xs, my + xs, mx + xs, my - xs],
                       fill=_X_CLR, width=xw)

    for r in range(size - 1):
        for c in range(size):
            if vedges[r][c] == 'x':
                mx = gx + c * cs
                my = gy + r * cs + cs // 2
                d.line([mx - xs, my - xs, mx + xs, my + xs],
                       fill=_X_CLR, width=xw)
                d.line([mx - xs, my + xs, mx + xs, my - xs],
                       fill=_X_CLR, width=xw)

    circle_r = int(28 * S)
    circle_bw = max(3, int(5 * S))
    for r in range(size):
        for c in range(size):
            cx, cy = gx + c * cs, gy + r * cs
            cell = grid[r][c]
            if cell == 'b':
                d.ellipse([cx - circle_r, cy - circle_r,
                           cx + circle_r, cy + circle_r], fill=_BLACK_CLR)
            elif cell == 'w':
                d.ellipse([cx - circle_r, cy - circle_r,
                           cx + circle_r, cy + circle_r],
                          fill=_WHITE_FILL, outline=_WHITE_BORDER,
                          width=circle_bw)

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
        cf = _font(int(30 * S))
        d.text((iw // 2, ih - cap_h // 2), move_name,
               fill=(80, 80, 80), anchor='mm', font=cf)

    out = img.resize((iw // S, ih // S), Image.LANCZOS)
    out.save(output)
    return output
