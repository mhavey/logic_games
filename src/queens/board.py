from PIL import Image, ImageDraw, ImageFont
import os
import copy

EXAMPLE_GAME = """
ba,ba,ba,bb,bb,ba,ba,ba
ba,ba,ba,ba,ba,bc,ba,ba
ba,ba,ba,ba,ba,bc,ba,bd
be,ba,ba,ba,ba,bc,ba,bd
be,ba,bf,bf,ba,ba,ba,ba
ba,ba,ba,ba,ba,bg,bg,bg
bh,ba,bh,ba,ba,bg,ba,bg
bh,bh,bh,ba,ba,ba,ba,ba
"""

MOVE_COLOR_OWNS_SEGMENT="color owns column/row"
MOVE_COLOR_ONLY_SEGMENT="color can only be in column/row"
MOVE_NCOLOR_OWNS_SEGMENT="n colors owns n column/row"
MOVE_NCOLOR_ONLY_SEGMENT="n color can only be in n column/row"
MOVE_ALLOW_ESSENTIAL="no block essential move"
MOVE_PLACE_AND_FOLLOW="place queen and follow-through"

_CELL = 150
_HDR = 70
_PAD = 25
_CORNER = 18
_S = 2
_RBW = 10

_BG = (240, 237, 232, 255)
_RBORDER = (50, 50, 55)
_HDR_CLR = (170, 170, 170)
_MX_CLR = (50, 50, 50)
_MC_CLR = (50, 50, 50)
_XSYM_CLR = (100, 95, 105)

_COLORS = {
    'a': (178, 158, 212),
    'b': (245, 195, 120),
    'c': (148, 195, 240),
    'd': (168, 212, 140),
    'e': (225, 225, 232),
    'f': (228, 125, 105),
    'g': (228, 228, 100),
    'h': (175, 165, 128),
    'i': (200, 140, 180),
    'j': (140, 200, 200),
    'k': (210, 180, 140),
    'l': (160, 190, 160),
    'm': (220, 160, 160),
    'n': (170, 180, 220),
    'o': (200, 210, 170),
    'p': (190, 160, 190),
}


def _get_color(key):
    if key in _COLORS:
        return _COLORS[key]
    h = (ord(key) * 137) % 360
    s, l = 0.45, 0.72
    import colorsys
    r, g, b = colorsys.hls_to_rgb(h / 360, l, s)
    return (int(r * 255), int(g * 255), int(b * 255))


def create_game_from_string(sgrid):
    lines = [l.strip() for l in sgrid.strip().split('\n') if l.strip()]
    grid = []
    colors = []
    for line in lines:
        cells = line.split(',')
        row_g = []
        row_c = []
        for cell in cells:
            cell = cell.strip()
            row_g.append(cell[0])
            row_c.append(cell[1])
        grid.append(row_g)
        colors.append(row_c)
    return {'size': len(grid), 'grid': grid, 'colors': colors}


def cross_moves(arr):
    return [['x', a[0], a[1]] for a in arr]



def follow_through(game, r, c):
    size = game['size']
    color = game['colors'][r - 1][c - 1]
    moves = [['q', r, c]]
    seen = {(r, c)}
    for row in range(1, size + 1):
        for col in range(1, size + 1):
            if (row, col) in seen:
                continue
            if row == r or col == c or game['colors'][row - 1][col - 1] == color:
                seen.add((row, col))
                moves.append(['x', row, col])
    for dr, dc in [(-1, -1), (-1, 1), (1, -1), (1, 1)]:
        nr, nc = r + dr, c + dc
        if 1 <= nr <= size and 1 <= nc <= size and (nr, nc) not in seen:
            moves.append(['x', nr, nc])
    return moves


def apply_moves(game, moves):
    result = copy.deepcopy(game)
    for symbol, r, c in moves:
        result['grid'][r - 1][c - 1] = symbol
    return result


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


def _darken(color, factor=0.6):
    return tuple(max(0, int(c * factor)) for c in color)


def _draw_queen(d, cx, cy, s, color):
    dark = _darken(color, 0.55)
    edge = _darken(color, 0.4)
    h = s * 0.8
    pts = [
        (cx - h, cy + s * 0.4),
        (cx - h, cy),
        (cx - h * 0.7, cy - s * 0.75),
        (cx - h * 0.35, cy - s * 0.15),
        (cx, cy - s * 0.85),
        (cx + h * 0.35, cy - s * 0.15),
        (cx + h * 0.7, cy - s * 0.75),
        (cx + h, cy),
        (cx + h, cy + s * 0.4),
    ]
    d.polygon(pts, fill=dark, outline=edge, width=max(1, int(s * 0.05)))
    dot_r = s * 0.1
    for px, py in [
        (cx - h * 0.7, cy - s * 0.75),
        (cx, cy - s * 0.85),
        (cx + h * 0.7, cy - s * 0.75),
    ]:
        d.ellipse([px - dot_r, py - dot_r, px + dot_r, py + dot_r],
                  fill=dark, outline=edge)


def _draw_x_symbol(d, cx, cy, sz):
    w = max(2, sz // 4)
    d.line([cx - sz, cy - sz, cx + sz, cy + sz], fill=_XSYM_CLR, width=w)
    d.line([cx - sz, cy + sz, cx + sz, cy - sz], fill=_XSYM_CLR, width=w)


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


def draw(game, checkmarks=None, errors=None, output='queens.png', move_name=None):
    if checkmarks is None:
        checkmarks = []
    if errors is None:
        errors = []

    S = _S
    size = game['size']
    grid = game['grid']
    colors = game['colors']

    cs = _CELL * S
    hdr = _HDR * S
    pad = _PAD * S
    corner = _CORNER * S
    cap_h = int(50 * S) if move_name else 0
    rbw = int(_RBW * S)
    gx = hdr + pad
    gy = hdr + pad
    gw = cs * size
    gh = cs * size
    iw = gw + hdr + pad * 2
    ih = gh + hdr + pad * 2 + cap_h

    img = Image.new('RGBA', (iw, ih), _BG)

    gl = Image.new('RGBA', (iw, ih), (0, 0, 0, 0))
    gd = ImageDraw.Draw(gl)

    for r in range(size):
        for c in range(size):
            clr = _get_color(colors[r][c])
            x1 = gx + c * cs
            y1 = gy + r * cs
            gd.rectangle([x1, y1, x1 + cs, y1 + cs], fill=clr + (255,))

    lbl_font = _font(int(32 * S))
    lbl_off = int(8 * S)
    for r in range(size):
        for c in range(size):
            clr = _get_color(colors[r][c])
            lbl_clr = _darken(clr, 0.65)
            x = gx + c * cs + lbl_off
            y = gy + r * cs + lbl_off
            gd.text((x, y), colors[r][c], fill=lbl_clr + (255,), anchor='lt', font=lbl_font)

    lw = max(2, int(3 * S))
    for r in range(size):
        for c in range(size):
            clr = _get_color(colors[r][c])
            line_clr = _darken(clr, 0.82)
            if c + 1 < size:
                x = gx + (c + 1) * cs
                y1 = gy + r * cs
                y2 = gy + (r + 1) * cs
                if colors[r][c] != colors[r][c + 1]:
                    gd.line([x, y1, x, y2], fill=_RBORDER, width=rbw)
                else:
                    gd.line([x, y1, x, y2], fill=line_clr, width=lw)
            if r + 1 < size:
                x1 = gx + c * cs
                x2 = gx + (c + 1) * cs
                y = gy + (r + 1) * cs
                if colors[r][c] != colors[r + 1][c]:
                    gd.line([x1, y, x2, y], fill=_RBORDER, width=rbw)
                else:
                    gd.line([x1, y, x2, y], fill=line_clr, width=lw)

    mask = Image.new('L', (iw, ih), 0)
    ImageDraw.Draw(mask).rounded_rectangle(
        [gx, gy, gx + gw, gy + gh], radius=corner, fill=255)
    gl.putalpha(mask)
    img.alpha_composite(gl)

    d = ImageDraw.Draw(img)
    d.rounded_rectangle([gx, gy, gx + gw, gy + gh],
                        radius=corner, outline=_RBORDER, width=rbw)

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
    x_sz = cs // 8
    for r in range(size):
        for c in range(size):
            cx = gx + c * cs + cs // 2
            cy = gy + r * cs + cs // 2
            sym = grid[r][c]
            if sym == 'q':
                clr = _get_color(colors[r][c])
                _draw_queen(d, cx, cy, sym_r, clr)
            elif sym == 'x':
                _draw_x_symbol(d, cx, cy, x_sz)

    ms = cs // 7
    for (row, col) in errors:
        r, c = row - 1, col - 1
        cx = gx + (c + 1) * cs - int(cs * 0.22)
        cy = gy + r * cs + int(cs * 0.22)
        _draw_mark_x(d, cx, cy, ms)
    for (row, col) in checkmarks:
        r, c = row - 1, col - 1
        cx = gx + (c + 1) * cs - int(cs * 0.22)
        cy = gy + r * cs + int(cs * 0.22)
        _draw_mark_check(d, cx, cy, ms)

    if move_name:
        cf = _font(int(28 * S))
        cx = gx + gw // 2
        cy = gy + gh + cap_h // 2
        d.text((cx, cy), move_name, fill=(100, 100, 100), anchor='mm', font=cf)

    final = img.resize((iw // S, ih // S), Image.LANCZOS)
    final.save(output, 'PNG')
    return output
