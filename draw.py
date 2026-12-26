"""Draw the branch star and its lift. The proof checker does not need ReportLab."""
from math import cos, pi, sin, hypot
from pathlib import Path
from reportlab.graphics import renderPDF, renderSVG
from reportlab.graphics.shapes import Circle, Drawing, Line, Path as Curve, Polygon, Rect, String
from reportlab.lib.colors import HexColor

ROOT = Path(__file__).resolve().parent
ink = HexColor("#162C41")
slate = HexColor("#486073")
teal = HexColor("#06766E")
rust = HexColor("#B34724")
paper = HexColor("#F5F8F8")
subtle = HexColor("#CCDBDE")
d = Drawing(500, 168)
d.add(Rect(0, 0, 500, 168, fillColor=paper, strokeColor=None))


def label(x, y, s, size=10, col=ink, font="Helvetica", anchor="middle"):
    d.add(String(x, y, s, fontName=font, fontSize=size, fillColor=col, textAnchor=anchor))


def indexed(x, y, s, j, col=ink):
    label(x-2, y, s, 12.5, col, "Times-Italic")
    label(x+3.5, y-2.5, str(j), 8, col)


def point(x, y, col, r=2.6):
    d.add(Circle(x, y, r, fillColor=col, strokeColor=None))


def arrow(x, y, dx, dy, col):
    u, v = dx / hypot(dx, dy), dy / hypot(dx, dy)
    d.add(Polygon([x+3*u, y+3*v, x-3*u-2*v, y-3*v+2*u,
                   x-3*u+2*v, y-3*v-2*u], fillColor=col, strokeColor=None))


label(97, 151, "FINITE BRANCH POINTS", 8, slate, "Helvetica-Bold")
label(348, 151, "FIVE ORIENTED PATHS", 8, slate, "Helvetica-Bold")
d.add(Line(194, 12, 194, 156, strokeColor=subtle, strokeWidth=.8))
cx, cy = 98, 77
for j in range(5):
    a = pi + j*2*pi/5
    x, y = cx+52*cos(a), cy+52*sin(a)
    col = rust if j == 0 else teal
    d.add(Line(cx, cy, x, y, strokeColor=col, strokeWidth=1.55))
    point(x, y, ink)
    indexed(cx+65*cos(a), cy+65*sin(a)-3.4, "b", j)
point(cx, cy, ink, 3)
label(cx+10, cy-3, "0", 10)
left, right, mid, base = 235, 463, 349, 77
for j in range(5):
    # Each cubic goes from Q_minus to Q_plus and reaches b_j at t = 1/2.
    rise = (2-j)*28
    col = rust if j == 0 else teal
    h = base+4*rise/3
    arc = Curve(strokeColor=col, fillColor=None, strokeWidth=1.4)
    arc.moveTo(left, base)
    arc.curveTo(303, h, 395, h, right, base)
    d.add(arc)
    point(mid, base+rise, col, 2.35)
    indexed(mid+10, base+rise+4.4, "e", j, col)
    t = .68
    a = 1-t
    x = a**3*left + 3*a*a*t*303 + 3*a*t*t*395 + t**3*right
    y = base + 4*rise*t*a
    arrow(x, y, 3*(a*a*68+2*a*t*92+t*t*68), 4*rise*(1-2*t), col)
for x in (left, right):
    point(x, base, ink, 3.5)
indexed(left-14, base-3, "Q", "-")
indexed(right+13, base-3, "Q", "+")
renderPDF.drawToFile(d, str(ROOT / "cycles.pdf"), title="A star and its lift")
svg = renderSVG.drawToString(d)
if isinstance(svg, bytes):
    svg = svg.decode("utf-8")
# The standalone SVG needs no external DTD.
svg = svg[svg.index("<svg "):]
svg = svg.replace("<title>...</title>", "<title>A star and its lift</title>")
svg = svg.replace("<desc>...</desc>", "<desc>Five branch points and the five paths "
                  "from the lower lift of zero to the upper lift.</desc>")
svg = svg.replace("font-family: Helvetica-Bold;", "font-family: Helvetica,Arial,sans-serif; font-weight: bold;")
svg = svg.replace("font-family: Helvetica;", "font-family: Helvetica,Arial,sans-serif;")
svg = svg.replace("font-family: Times-Italic;", "font-family: Times,serif; font-style: italic;")
svg = svg.replace(' transform=""', "")
(ROOT / "cycles.svg").write_bytes(svg.replace("\r\n", "\n").encode("utf-8"))
