"""Draws the application icon (same mark as favicon.svg) at 1024 px, then PNG / ICO / ICNS."""
import sys
from pathlib import Path
import cairocffi as cairo
from PIL import Image
out = Path(sys.argv[1]); S = 1024
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, S, S); c = cairo.Context(surf)
k = S / 32.0
def rr(x, y, w, h, r):
    c.new_sub_path(); c.arc(x+w-r, y+r, r, -1.5708, 0); c.arc(x+w-r, y+h-r, r, 0, 1.5708)
    c.arc(x+r, y+h-r, r, 1.5708, 3.14159); c.arc(x+r, y+r, r, 3.14159, 4.71239); c.close_path()
m = 1.2 * k  # transparent margin, like platform icon grids
rr(m, m, S-2*m, S-2*m, 6*k*0.95); c.set_source_rgb(0x0b/255, 0x12/255, 0x20/255); c.fill()
s = (S-2*m)/S
def P(x, y): return (m + x*k*s, m + y*k*s)
c.move_to(*P(6,23)); [c.line_to(*P(x,y)) for x,y in ((13,11),(18,18),(21,14),(26,23))]; c.close_path()
c.set_source_rgb(0xe8/255, 0x74/255, 0x2c/255); c.set_line_width(2.4*k*s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
surf.write_to_png(str(out/"icon-1024.png"))
im = Image.open(out/"icon-1024.png").convert("RGBA")
im.resize((512,512), Image.LANCZOS).save(out/"icon.png")
im.save(out/"icon.ico", sizes=[(16,16),(24,24),(32,32),(48,48),(64,64),(128,128),(256,256)])
im.save(out/"icon.icns")
(out/"icon-1024.png").unlink()
