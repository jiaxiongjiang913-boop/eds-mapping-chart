import matplotlib.pyplot as plt
import numpy as np
import matplotlib
import argparse
import os
import json

matplotlib.use('Agg')

# Nature journal style — gray-toned muted palette (色盲友好)
DEFAULT_COLORS = ['#7D8A90', '#A8A5A0', '#C4C0BB', '#929590', '#B2AFAA',
                  '#899295', '#9E9B96', '#BAB6B2', '#758286', '#AEABA6']


def make_donut(ax, elements, values, colors, title):
    n = len(values)
    sorted_idx = np.argsort(values)
    explode = np.zeros(n)
    explode[sorted_idx[0]] = 0.08
    explode[sorted_idx[1]] = 0.08

    wedges, _ = ax.pie(
        values, labels=None, colors=colors[:n], explode=explode,
        startangle=90,
        wedgeprops={'linewidth': 1.5, 'edgecolor': 'white', 'width': 0.4}
    )
    for w, e, v, ex in zip(wedges, elements, values, explode):
        ang = np.deg2rad((w.theta2 + w.theta1) / 2)
        r = 1.25 if ex > 0 else 1.15
        x, y = r * np.cos(ang), r * np.sin(ang)
        ax.text(x, y, f'{e}-{v:.2f}%', ha='center', va='center',
                fontsize=8.5, fontweight='bold', color='black')
    ax.set_title(title, fontsize=10, fontweight='bold', pad=10)


def main():
    parser = argparse.ArgumentParser(
        description='Generate Nature-style EDS/EPMA/Mapping element donut charts'
    )
    parser.add_argument('--elements', nargs='+', required=True,
                        help='Element names, e.g. O Te Bi')
    parser.add_argument('--wt', nargs='+', type=float, required=True,
                        help='Weight percent values')
    parser.add_argument('--at', nargs='+', type=float, required=True,
                        help='Atomic percent values')
    parser.add_argument('--colors', nargs='+', default=None,
                        help='Custom wedge colors (hex)')
    parser.add_argument('--output', '-o', default=None,
                        help='Output path (default: Desktop)')
    parser.add_argument('--title', '-t', default='Element Distribution',
                        help='Figure title (not displayed, for filename)')
    parser.add_argument('--dpi', type=int, default=300,
                        help='Output resolution (default: 300)')
    parser.add_argument('--at-only', action='store_true', default=False,
                        help='Only show At% chart')
    parser.add_argument('--figsize', type=float, default=None,
                        help='Figure size in inches (default: calculated from DPI)')
    args = parser.parse_args()

    elements = args.elements
    wt_values = args.wt
    at_values = args.at
    colors = args.colors if args.colors else DEFAULT_COLORS

    if len(elements) != len(wt_values) or len(elements) != len(at_values):
        raise ValueError('Number of elements must match Wt% and At% entries')

    if sum(wt_values) > 101 or sum(wt_values) < 99:
        print(f'Warning: Wt% sum = {sum(wt_values):.2f} (expected ~100)')

    plt.rcParams.update({
        'font.family': 'sans-serif',
        'font.sans-serif': ['Arial', 'Helvetica', 'DejaVu Sans'],
        'font.size': 9,
        'axes.titlesize': 11,
        'axes.titleweight': 'bold',
        'figure.dpi': args.dpi,
        'savefig.dpi': args.dpi,
        'savefig.bbox': 'tight',
        'savefig.pad_inches': 0.05,
    })

    if args.at_only:
        dpi = args.dpi
        size_inch = args.figsize if args.figsize else 1024 / dpi
        figsize = (size_inch, size_inch)
        fig, ax = plt.subplots(1, 1, figsize=figsize)
        make_donut(ax, elements, at_values, colors, 'Atomic Percent (At%)')
    else:
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.5, 4.2))
        make_donut(ax1, elements, wt_values, colors, 'Weight Percent (Wt%)')
        make_donut(ax2, elements, at_values, colors, 'Atomic Percent (At%)')

    plt.tight_layout()

    if args.output:
        out_path = args.output
    else:
        desktop = os.path.join(os.path.expanduser('~'), 'Desktop')
        safe_title = args.title.replace(' ', '_').replace('/', '_')
        out_path = os.path.join(desktop, f'{safe_title}_donut.png')

    fig.savefig(out_path, dpi=args.dpi, facecolor='white', edgecolor='none')
    plt.close()
    print(f'Chart saved: {out_path}')


if __name__ == '__main__':
    main()
