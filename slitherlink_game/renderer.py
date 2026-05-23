import matplotlib.pyplot as plt

from .generator import SlitherlinkPuzzle


def _render_base(puzzle: SlitherlinkPuzzle, fig_size=(8, 8)):
    fig, ax = plt.subplots(figsize=fig_size)

    if puzzle.points:
        xs, ys = zip(*puzzle.points)
        ax.scatter(xs, ys, color="gray", s=20)

    for (cx, cy), clue in puzzle.clues.items():
        ax.annotate(
            str(clue),
            ((cx + 0.5) * puzzle.spacing, (cy + 0.5) * puzzle.spacing),
            fontsize=14,
            ha="center",
            va="center",
            color="black",
        )

    ax.set_aspect("equal")
    ax.axis("off")
    return fig, ax


def plot_puzzle(puzzle: SlitherlinkPuzzle, figsize=(8, 8), save_path: str = None):
    fig, ax = _render_base(puzzle, figsize=figsize)
    if save_path:
        fig.savefig(save_path, bbox_inches="tight")
    plt.show()


def plot_solution(puzzle: SlitherlinkPuzzle, figsize=(8, 8), save_path: str = None):
    fig, ax = _render_base(puzzle, figsize=figsize)
    path_xs, path_ys = zip(*puzzle.path)
    ax.plot(path_xs, path_ys, "-o", color="red", linewidth=2, markersize=4)
    if save_path:
        fig.savefig(save_path, bbox_inches="tight")
    plt.show()
