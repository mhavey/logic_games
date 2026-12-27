from PIL import Image, ImageDraw, ImageFont
import os

EXAMPLE_GAME = """
h,f,b,b,b,b
b,b=b,b=b,b
b,b,b,b,h,f
f,f,b,b,b,b
b,b=b,b=b,b
b,b,b,b,f,h
"""

MOVE_BLOCK_TREY="Block the trey"
MOVE_END_COLOR="End color"
MOVE_SPLIT_TREY="Split the trey"
MOVE_EQUALS="Set equal symbols"
MOVE_INEQUALS="Set unequal symbols"
MOVE_BALANCE="Balance the row/column"

_CELL = 150
_HDR = 70
_PAD = 25
_CORNER = 18
_S = 2

_BG = (240, 237, 232, 255)
_GRID_BG = (255, 255, 255, 255)
_LINE = (218, 215, 210)
_BORDER = (208, 205, 198)
_FILLED = (242, 233, 215, 255)
_MOON = (90, 143, 198, 255)
_SUN = (245, 171, 45, 255)
_SUN_EDGE = (200, 140, 28, 255)
_HDR_CLR = (170, 170, 170)
_CON_CLR = (140, 120, 90)
_MX_CLR = (50, 50, 50)
_MC_CLR = (50, 50, 50)


def create_game_from_string(sgrid):
    lines = [l.strip() for l in sgrid.strip().split('\n') if l.strip()]
    size = len(lines)
    grid = []
    constraints = []
    for r, line in enumerate(lines):
        row = []
        i = 0
        while i < len(line):
            ch = line[i]
            if ch in 'fhb':
                row.append(ch)
                i += 1
            elif ch == ',':
                i += 1
            elif ch in '=x':
                c = len(row) - 1
                constraints.append(((r, c), (r, c + 1), ch))
                i += 1
            else:
                i += 1
        grid.append(row)
    return {'size': size, 'grid': grid, 'constraints': constraints}


def goal(game):
    pass


def validate(game):
    pass


def move(game, r, c, symbol):
    pass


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


def _draw_moon(img, cx, cy, r):
    w, h = img.size
    mask = Image.new('L', (w, h), 0)
    d = ImageDraw.Draw(mask)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=255)
    ox = int(r * 0.55)
    oy = int(r * 0.08)
    cr = int(r * 0.82)
    d.ellipse([cx - cr + ox, cy - cr - oy, cx + cr + ox, cy + cr - oy], fill=0)
    blue = Image.new('RGBA', (w, h), _MOON)
    blue.putalpha(mask)
    img.alpha_composite(blue)


def _draw_sun(d, cx, cy, r):
    bw = max(2, r // 10)
    d.ellipse([cx - r, cy - r, cx + r, cy + r],
              fill=_SUN, outline=_SUN_EDGE, width=bw)


def _draw_constraint(d, x, y, ct, s):
    if ct == '=':
        hw = int(12 * s)
        th = max(2, int(2.5 * s))
        gap = int(4.5 * s)
        d.rectangle([x - hw, y - gap - th, x + hw, y - gap], fill=_CON_CLR)
        d.rectangle([x - hw, y + gap, x + hw, y + gap + th], fill=_CON_CLR)
    elif ct == 'x':
        sz = int(10 * s)
        w = max(2, int(3 * s))
        d.line([x - sz, y - sz, x + sz, y + sz], fill=_CON_CLR, width=w)
        d.line([x - sz, y + sz, x + sz, y - sz], fill=_CON_CLR, width=w)


def _draw_mark_x(d, cx, cy, sz):
    w = max(4, sz // 3)
    d.line([cx - sz, cy - sz, cx + sz, cy + sz], fill=_MX_CLR, width=w)
    d.line([cx - sz, cy + sz, cx + sz, cy - sz], fill=_MX_CLR, width=w)


def _draw_mark_check(d, cx, cy, sz):
    w = max(2, sz // 4)
    pts = [(cx - sz * 0.4, cy),
           (cx - sz * 0.05, cy + sz * 0.45),
           (cx + sz * 0.5, cy - sz * 0.35)]
    d.line(pts, fill=_MC_CLR, width=w, joint='curve')


def draw(game: str, checkmarks=None, errors=None, output='tango.png', move_name=None):
    if isinstance(game, str):
        game = create_game_from_string(game)
    if checkmarks is None:
        checkmarks = []
    if errors is None:
        errors = []

    S = _S
    size = game['size']
    grid = game['grid']
    constraints = game.get('constraints', [])

    cs = _CELL * S
    hdr = _HDR * S
    pad = _PAD * S
    corner = _CORNER * S
    cap_h = int(50 * S) if move_name else 0
    gx = hdr + pad
    gy = hdr + pad
    gw = cs * size
    gh = cs * size
    iw = gw + hdr + pad * 2
    ih = gh + hdr + pad * 2 + cap_h

    img = Image.new('RGBA', (iw, ih), _BG)

    gl = Image.new('RGBA', (iw, ih), (0, 0, 0, 0))
    gd = ImageDraw.Draw(gl)
    gd.rectangle([gx, gy, gx + gw, gy + gh], fill=_GRID_BG)

    for r in range(size):
        for c in range(size):
            if grid[r][c] != 'b':
                x1 = gx + c * cs
                y1 = gy + r * cs
                gd.rectangle([x1, y1, x1 + cs, y1 + cs], fill=_FILLED)

    for i in range(1, size):
        x = gx + i * cs
        gd.line([x, gy, x, gy + gh], fill=_LINE, width=max(1, S))
        y = gy + i * cs
        gd.line([gx, y, gx + gw, y], fill=_LINE, width=max(1, S))

    mask = Image.new('L', (iw, ih), 0)
    ImageDraw.Draw(mask).rounded_rectangle(
        [gx, gy, gx + gw, gy + gh], radius=corner, fill=255)
    gl.putalpha(mask)
    img.alpha_composite(gl)

    d = ImageDraw.Draw(img)
    d.rounded_rectangle([gx, gy, gx + gw, gy + gh],
                        radius=corner, outline=_BORDER, width=max(2, S))

    hf = _font(int(40 * S))
    for c in range(size):
        x = gx + c * cs + cs // 2
        y = pad + hdr // 2
        d.text((x, y), str(c + 1), fill=_HDR_CLR, anchor='mm', font=hf)
    for r in range(size):
        x = pad + hdr // 2
        y = gy + r * cs + cs // 2
        d.text((x, y), str(r + 1), fill=_HDR_CLR, anchor='mm', font=hf)

    sym_r = cs // 4
    for r in range(size):
        for c in range(size):
            cx = gx + c * cs + cs // 2
            cy = gy + r * cs + cs // 2
            s = grid[r][c]
            if s == 'f':
                _draw_sun(d, cx, cy, sym_r)
            elif s == 'h':
                _draw_moon(img, cx, cy, sym_r)
                d = ImageDraw.Draw(img)

    for (r1, c1), (r2, c2), ct in constraints:
        if r1 == r2:
            cx = gx + (c1 + 1) * cs
            cy = gy + r1 * cs + cs // 2
        else:
            cx = gx + c1 * cs + cs // 2
            cy = gy + (r1 + 1) * cs
        _draw_constraint(d, cx, cy, ct, S)

    ms = cs // 5
    for (row, col) in errors:
        r, c = row - 1, col - 1
        cx = gx + c * cs + cs // 2
        cy = gy + r * cs + cs // 2
        _draw_mark_x(d, cx, cy - ms // 3, ms)
    for (row, col) in checkmarks:
        r, c = row - 1, col - 1
        cx = gx + c * cs + cs // 2
        cy = gy + r * cs + cs // 2
        _draw_mark_check(d, cx + ms, cy - ms // 3, ms)

    if move_name:
        cf = _font(int(28 * S))
        cx = gx + gw // 2
        cy = gy + gh + cap_h // 2
        d.text((cx, cy), move_name, fill=(100, 100, 100), anchor='mm', font=cf)

    final = img.resize((iw // S, ih // S), Image.LANCZOS)
    final.save(output, 'PNG')
    return output

