import sys
from plot_manager import plot_thickness, plot_passes


def main():
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("passes", "all"):
        plot_passes()
    if which in ("thickness", "all"):
        plot_thickness()
