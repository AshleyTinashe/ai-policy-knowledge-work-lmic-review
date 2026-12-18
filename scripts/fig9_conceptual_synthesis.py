import sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, FancyArrowPatch, Rectangle, Polygon, Arc, Wedge

OUT = sys.argv[1]
PINK, GREEN, BLUE = '#FF1493', '#3CB371', '#20B2AA'
INK, INK2 = '#1a1a1a', '#4d4d4d'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'savefig.dpi': 300, 'savefig.bbox': 'tight'})

fig, ax = plt.subplots(figsize=(8.6, 5.6))
ax.set_xlim(-6.2, 6.2); ax.set_ylim(-3.9, 3.9); ax.set_aspect('equal'); ax.axis('off')

R, D = 3.5, 1.6
L = Circle((-D, 0), R, fc='#FDE7F1', ec=PINK, lw=2)
Rt = Circle((D, 0), R, fc='#DDF4F2', ec=BLUE, lw=2)
ax.add_patch(L); ax.add_patch(Rt)
lens = Circle((D, 0), R, fc='#E3F5E8', ec='none'); ax.add_patch(lens); lens.set_clip_path(Circle((-D, 0), R, transform=ax.transData))
ax.add_patch(Circle((-D, 0), R, fc='none', ec=PINK, lw=2)); ax.add_patch(Circle((D, 0), R, fc='none', ec=BLUE, lw=2))

# ---- left icon: AI (network of nodes) ----
cx, cy = -3.55, 0.6
nodes = [(cx - 0.55, cy + 0.45), (cx - 0.55, cy - 0.45), (cx, cy + 0.65), (cx, cy), (cx, cy - 0.65), (cx + 0.55, cy)]
for a in nodes[:2]:
    for b in nodes[2:5]:
        ax.plot([a[0], b[0]], [a[1], b[1]], color=PINK, lw=1, alpha=0.6)
for b in nodes[2:5]:
    ax.plot([b[0], nodes[5][0]], [b[1], nodes[5][1]], color=PINK, lw=1, alpha=0.6)
for n in nodes:
    ax.add_patch(Circle(n, 0.12, fc='white', ec=PINK, lw=1.6, zorder=3))
ax.text(cx, -0.75, 'AI\ncapabilities', ha='center', va='center', fontsize=12, fontweight='bold', color=INK)

# ---- right icon: public institution (building) ----
bx, by = 3.55, 0.55
ax.add_patch(Polygon([(bx - 0.75, by + 0.35), (bx + 0.75, by + 0.35), (bx, by + 0.8)], closed=True, fc=BLUE, ec=BLUE))
for i in range(4):
    x = bx - 0.55 + i * 0.367
    ax.add_patch(Rectangle((x - 0.07, by - 0.45), 0.14, 0.75, fc=BLUE, ec='none'))
ax.add_patch(Rectangle((bx - 0.8, by - 0.6), 1.6, 0.14, fc=BLUE, ec='none'))
ax.text(bx, -0.75, 'Public\nadministration', ha='center', va='center', fontsize=12, fontweight='bold', color=INK)

# ---- overlap: three conditions as icons ----
def badge(y, n):
    ax.add_patch(Circle((-0.82, y + 0.0), 0.17, fc=GREEN, ec='none', zorder=4))
    ax.text(-0.82, y + 0.0, n, ha='center', va='center', color='white', fontsize=8, fontweight='bold', zorder=5)

# 1 processes: three boxes with arrows
y1 = 2.15
for i, x in enumerate([-0.45, 0.1, 0.65]):
    ax.add_patch(FancyBboxPatch((x - 0.16, y1 - 0.13), 0.32, 0.26, boxstyle='round,pad=0.02,rounding_size=0.05', fc='white', ec=GREEN, lw=1.5, zorder=3))
for x0 in [-0.27, 0.28]:
    ax.add_patch(FancyArrowPatch((x0, y1), (x0 + 0.19, y1), arrowstyle='-|>', mutation_scale=7, color=GREEN, lw=1.2, zorder=3))
ax.text(0.1, y1 - 0.42, 'Alignment with\npolicy workflows', ha='center', va='top', fontsize=9, color=INK, linespacing=1.2)
badge(y1, '1')

# 2 accountability: document with tick
y2 = 0.5
ax.add_patch(Polygon([(-0.25, y2 - 0.33), (0.25, y2 - 0.33), (0.25, y2 + 0.2), (0.12, y2 + 0.33), (-0.25, y2 + 0.33)], closed=True, fc='white', ec=GREEN, lw=1.5, zorder=3))
for k in range(3):
    ax.plot([-0.15, 0.1], [y2 + 0.15 - k * 0.12, y2 + 0.15 - k * 0.12], color=GREEN, lw=1, zorder=4)
ax.add_patch(Circle((0.25, y2 - 0.25), 0.17, fc=GREEN, ec='white', lw=1.2, zorder=5))
ax.plot([0.18, 0.24, 0.33], [y2 - 0.25, y2 - 0.31, y2 - 0.18], color='white', lw=1.4, zorder=6, solid_capstyle='round')
ax.text(0, y2 - 0.55, 'Verifiable outputs and\nclear accountability', ha='center', va='top', fontsize=9, color=INK, linespacing=1.2)
badge(y2, '2')

# 3 collaboration: two people with a cycle
y3 = -1.2
for x, c in [(-0.3, PINK), (0.3, BLUE)]:
    ax.add_patch(Circle((x, y3 + 0.17), 0.1, fc=c, ec='none', zorder=4))
    ax.add_patch(Wedge((x, y3 - 0.12), 0.2, 0, 180, fc=c, ec='none', zorder=4))
ax.add_patch(Arc((0, y3 + 0.02), 1.05, 0.6, theta1=20, theta2=160, color=GREEN, lw=1.4, zorder=3))
ax.add_patch(FancyArrowPatch((0.5, y3 + 0.11), (0.47, y3 + 0.05), arrowstyle='-|>', mutation_scale=7, color=GREEN, lw=1.2, zorder=3))
ax.add_patch(Arc((0, y3 + 0.02), 1.05, 0.6, theta1=200, theta2=340, color=GREEN, lw=1.4, zorder=3))
ax.add_patch(FancyArrowPatch((-0.5, y3 - 0.07), (-0.47, y3 - 0.01), arrowstyle='-|>', mutation_scale=7, color=GREEN, lw=1.2, zorder=3))
ax.text(0, y3 - 0.5, 'Collaborative design\nand refinement', ha='center', va='top', fontsize=9, color=INK, linespacing=1.2)
badge(y3, '3')

ax.text(0, 3.72, 'Policy value', ha='center', va='bottom', fontsize=12, fontweight='bold', color='#1B6B3F')
ax.add_patch(FancyArrowPatch((0, 3.68), (0, 2.55), arrowstyle='-|>', mutation_scale=10, color='#1B6B3F', lw=1.3))

fig.savefig(OUT + '.png'); fig.savefig(OUT + '.svg')
print('ok')
