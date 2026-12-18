import sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle

OUT = sys.argv[1]
PINK, GREEN, BLUE = '#FF1493', '#3CB371', '#20B2AA'
INK, INK2 = '#1a1a1a', '#4d4d4d'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'savefig.dpi': 300, 'savefig.bbox': 'tight'})

fig, ax = plt.subplots(figsize=(7.6, 7.3))
ax.set_xlim(-5.8, 5.8); ax.set_ylim(-5.3, 5.6); ax.set_aspect('equal'); ax.axis('off')

R = 3.3
C = {'top': ((0, 1.95), BLUE), 'left': ((-2.0, -1.5), GREEN), 'right': ((2.0, -1.5), PINK)}
for (xy, c) in C.values():
    ax.add_patch(Circle(xy, R, fc=c, alpha=0.16, ec='none'))
for (xy, c) in C.values():
    ax.add_patch(Circle(xy, R, fc='none', ec=c, lw=2))

ax.add_patch(Circle((0, -0.3), 0.85, fc='white', ec=INK, lw=1.8, zorder=5))
ax.text(0, -0.3, 'Review\nscope', ha='center', va='center', fontsize=12, fontweight='bold', color=INK, zorder=6, linespacing=1.2)

def label(x, y, title, body):
    ax.text(x, y, title, ha='center', va='bottom', fontsize=12, fontweight='bold', color=INK, linespacing=1.2)
    ax.text(x, y - 0.25, body, ha='center', va='top', fontsize=9, color=INK2, linespacing=1.35)

label(0, 3.55, 'Policy knowledge work', 'Analytical work directed at\npolicy across the policy cycle')
label(-3.15, -2.0, 'AI-enabled\nsystems', 'Inference-based AI:\nmachine learning,\nNLP, knowledge-based\nand generative AI')
label(3.15, -2.0, 'LMIC public\nadministrations', 'Public bodies in\nlow-, lower-middle-\nand upper-middle-\nincome countries')

fig.savefig(OUT + '.png'); fig.savefig(OUT + '.svg')
print('ok')
