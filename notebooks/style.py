"""
Shared style + helpers for every project notebook.

Use at the top of a notebook:
    from style import *
    setup_style()

What is in here
---------------
- PALETTE        8 colourblind-safe colours, in a FIXED order (the order is what keeps
                 neighbouring colours distinguishable for colourblind readers).
- TEAM_COLORS    one fixed colour per team. The same team is ALWAYS the same colour,
                 in every chart, in every notebook.
- team_color()   colour for one team (newer/small teams -> grey "Other").
- cat_colors()   colours for non-team categories (e.g. dismissal types, Win/Draw/Tie).
- SEQ_BLUE       light -> dark blue ramp for "how much" (heatmaps).
- decade_label() "1990s", and "2020s*" for the partial 2020s decade.
- profile_table()  one-row-per-column summary of a DataFrame ("before" snapshot).
- nice_table()     rounds numbers + adds thousands separators for display().
- CleaningLog      collects cleaning steps -> the cleaning-log table.
- save_chart()     saves matplotlib or plotly figures to ../figures/.

Palette checks (run with the dataviz validator, light mode, white background):
  lightness PASS, chroma PASS, colourblind separation of neighbours PASS (worst dE 11.8),
  normal-vision separation PASS (worst dE 20.5).
  Contrast WARN: orange, aqua, yellow and pink are below 3:1 on white, so charts that use
  them must carry direct labels or be shown next to a table of the values.
Rules: max 8 coloured series per chart; anything beyond that is folded into grey "Other".
For scatter plots / maps / small multiples (where any two colours can touch) use at most
the first 3 slots.
"""
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import pandas as pd

# --------------------------------------------------------------------------------------
# Folders (relative to this file, so it works from any notebook in notebooks/)
# --------------------------------------------------------------------------------------
PROJECT_DIR = Path(__file__).resolve().parent.parent
FIG_DIR = PROJECT_DIR / "figures"
DATA_DIR = PROJECT_DIR / "dataset" / "data"      # holds match_lookup.csv
CLEAN_DIR = PROJECT_DIR / "dataset" / "cleaned"
LOOKUP_CSV = DATA_DIR / "match_lookup.csv"
RAW_DIR = PROJECT_DIR / "dataset" / "raw"

# --------------------------------------------------------------------------------------
# Colours
# --------------------------------------------------------------------------------------
PALETTE = [
    "#257de0",  # 1 blue
    "#f47230",  # 2 orange
    "#00b894",  # 3 aqua
    "#f2a600",  # 4 yellow
    "#ee7fac",  # 5 pink
    "#008a17",  # 6 green
    "#6a4ce2",  # 7 violet
    "#ec4647",  # 8 red
]
OTHER_GREY = "#a3a3a3"   # "Other" / everything outside the 8 slots
INK = "#191919"          # main text
INK_SECOND = "#666666"   # axis labels, ticks, legend, subtitles
GRID = "#e7e7e7"         # gridlines (quiet)
AXIS = "#c2c2c2"         # axis / baseline

# Fixed team -> colour. Listed in slot order: keep this order in legends and stacks,
# because the order is what keeps neighbouring colours colourblind-safe.
TEAM_ORDER = [
    "England",        # blue
    "India",          # orange
    "South Africa",   # aqua
    "Australia",      # yellow
    "Sri Lanka",      # pink
    "Pakistan",       # green
    "New Zealand",    # violet
    "West Indies",    # red
]
TEAM_COLORS = dict(zip(TEAM_ORDER, PALETTE))
# Teams with few Tests share the grey "Other" colour (8-colour limit).
OTHER_TEAMS = ["Bangladesh", "Zimbabwe", "Afghanistan", "Ireland", "ICC World XI"]
TEAM_COLORS.update({t: OTHER_GREY for t in OTHER_TEAMS})
TEAM_COLORS["Other"] = OTHER_GREY


def team_color(team):
    """Fixed colour for a team name (unknown or small teams -> grey)."""
    return TEAM_COLORS.get(team, OTHER_GREY)


def team_group(team):
    """Map a team to itself if it has its own colour, else to 'Other'."""
    return team if team in TEAM_ORDER else "Other"


def cat_colors(categories, other="Other"):
    """Colours for non-team categories, assigned in fixed slot order.

    Pass the categories in the order you will plot them. 'Other' is always grey.
    More than 8 named categories is an error: fold the small ones into 'Other' first.
    """
    named = [c for c in categories if c != other]
    if len(named) > len(PALETTE):
        raise ValueError(f"{len(named)} categories > 8 colours: fold small ones into '{other}'")
    colors = dict(zip(named, PALETTE))
    if other in categories:
        colors[other] = OTHER_GREY
    return colors


# Sequential (one hue, light -> dark) for magnitude, e.g. heatmaps
SEQ_BLUE = ["#cce3fd", "#9dc8f7", "#6aabf1", "#338ced", "#2370cd", "#1757ac", "#0e3d7e"]
SEQ_CMAP = mpl.colors.LinearSegmentedColormap.from_list("seq_blue", SEQ_BLUE)
# Diverging (blue <-> grey <-> red) for above/below a baseline
DIVERGING = ["#1757ac", "#519ced", "#efefef", "#f07a7a", "#c42b2c"]
DIV_CMAP = mpl.colors.LinearSegmentedColormap.from_list("div_blue_red", DIVERGING)

# --------------------------------------------------------------------------------------
# Time helpers
# --------------------------------------------------------------------------------------
PARTIAL_DECADE = 2020  # data ends 2024-03-30, so the 2020s are incomplete


def decade_label(decade):
    """1990 -> '1990s'; the partial 2020s get a star: '2020s*'."""
    decade = int(decade)
    return f"{decade}s*" if decade == PARTIAL_DECADE else f"{decade}s"


PARTIAL_NOTE = "* 2020s is partial: data ends March 2024"

# --------------------------------------------------------------------------------------
# Chart style
# --------------------------------------------------------------------------------------


def setup_style():
    """Apply the shared look to matplotlib and plotly. Call once per notebook."""
    mpl.rcParams.update({
        "figure.figsize": (10, 5.5),
        "figure.dpi": 110,
        "savefig.dpi": 200,
        "savefig.bbox": "tight",
        "figure.facecolor": "white",
        "axes.facecolor": "white",
        "font.family": "sans-serif",
        "font.sans-serif": ["Segoe UI", "Arial", "DejaVu Sans"],
        "font.size": 11,
        "text.color": INK,
        "axes.titlesize": 14,
        "axes.titleweight": "bold",
        "axes.titlelocation": "left",
        "axes.titlecolor": INK,
        "axes.labelsize": 11,
        "axes.labelcolor": INK_SECOND,
        "axes.edgecolor": AXIS,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "axes.grid.axis": "y",
        "axes.axisbelow": True,
        "axes.prop_cycle": mpl.cycler(color=PALETTE),
        "grid.color": GRID,
        "grid.linewidth": 0.8,
        "xtick.color": INK_SECOND,
        "ytick.color": INK_SECOND,
        "legend.frameon": False,
        "legend.fontsize": 10,
        "lines.linewidth": 2,
        "lines.markersize": 6,
    })
    try:
        import plotly.graph_objects as go
        import plotly.io as pio

        pio.templates["cricket"] = go.layout.Template(layout=dict(
            font=dict(family="Segoe UI, Arial, sans-serif", size=13, color=INK),
            title=dict(x=0.01, xanchor="left", font=dict(size=18)),
            colorway=PALETTE,
            plot_bgcolor="white",
            paper_bgcolor="white",
            xaxis=dict(showgrid=False, linecolor=AXIS, tickfont=dict(color=INK_SECOND)),
            yaxis=dict(gridcolor=GRID, zeroline=False, linecolor=AXIS,
                       tickfont=dict(color=INK_SECOND)),
            hoverlabel=dict(bgcolor="white", font_size=12),
            legend=dict(bgcolor="rgba(0,0,0,0)"),
        ))
        pio.templates.default = "plotly_white+cricket"
    except ImportError:
        print("plotly not installed: matplotlib style applied only")


def add_note(ax, text, y=-0.14):
    """Small grey note under a matplotlib chart (e.g. data source, partial decade)."""
    ax.text(0, y, text, transform=ax.transAxes, fontsize=9, color=INK_SECOND, va="top")


def save_chart(fig, name, html=True):
    """Save a chart to ../figures/<name>.png (plotly figures also get <name>.html).

    name should follow the convention '<table>_XX_name', e.g. 'batting_01_strike_rate'.
    Returns the list of saved paths.
    """
    path_stem = Path(name)
    if path_stem.parent == Path("."):
        folder = {
            "batting": "Batting_EDA", "bowling": "Bowling_EDA", "matches": "Matches_EDA",
            "players": "PLayers_EDA", "fow": "FOW_Partnership_EDA", "partnership": "FOW_Partnership_EDA",
        }.get(path_stem.name.split("_", 1)[0])
        if folder:
            path_stem = Path(folder) / path_stem
    path_stem = FIG_DIR / path_stem
    path_stem.parent.mkdir(parents=True, exist_ok=True)
    saved = []
    if hasattr(fig, "savefig"):                         # matplotlib
        path = path_stem.with_suffix(".png")
        fig.savefig(path)
        saved.append(path)
    elif hasattr(fig, "write_html"):                    # plotly
        if html:
            path = path_stem.with_suffix(".html")
            fig.write_html(path, include_plotlyjs="directory")
            saved.append(path)
        try:
            path = path_stem.with_suffix(".png")
            fig.write_image(path, width=1100, height=600, scale=2)
            saved.append(path)
        except Exception as e:                          # kaleido missing / no browser
            print(f"PNG export skipped ({e.__class__.__name__}): {e}")
    else:
        raise TypeError("save_chart expects a matplotlib or plotly figure")
    for p in saved:
        print("saved", p.relative_to(PROJECT_DIR))
    return saved

# --------------------------------------------------------------------------------------
# Tables
# --------------------------------------------------------------------------------------


def profile_table(df, n_examples=3):
    """One row per column: type, missing count/%, unique values, min/median/max, examples."""
    rows = []
    for col in df.columns:
        s = df[col]
        num = pd.api.types.is_numeric_dtype(s) and not pd.api.types.is_bool_dtype(s)
        rows.append({
            "column": col,
            "type": str(s.dtype),
            "missing": int(s.isna().sum()),
            "missing %": round(100 * s.isna().mean(), 1),
            "unique": int(s.nunique()),
            "min": s.min() if num else "",
            "median": s.median() if num else "",
            "max": s.max() if num else "",
            "examples": ", ".join(map(str, s.dropna().unique()[:n_examples])),
        })
    return pd.DataFrame(rows).set_index("column")


def nice_table(df, decimals=0):
    """Display-ready copy: numbers rounded and given thousands separators (1,234)."""
    def fmt(x):
        if isinstance(x, (int, float)) and not isinstance(x, bool) and pd.notna(x):
            return f"{x:,.{decimals}f}"
        return x
    return df.map(fmt) if hasattr(df, "map") else df.applymap(fmt)


class CleaningLog:
    """Collect one entry per cleaning step, then show them as a table.

    log = CleaningLog()
    log.add("Drop DNB rows", "11,369 rows have no runs", "Removed them", before=101574, after=90205)
    display(log.table())
    """

    def __init__(self):
        self.steps = []

    def add(self, step, problem, fix, before=None, after=None, why=""):
        self.steps.append({"step": step, "problem": problem, "fix": fix, "why": why,
                           "before": before, "after": after})

    def table(self):
        t = pd.DataFrame(self.steps)
        t.index = range(1, len(t) + 1)
        return nice_table(t)
