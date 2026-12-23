# ruff: noqa: B018

import marimo

__generated_with = '0.25.2'
app = marimo.App(width='full')


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Imports
    """)
    return


@app.cell
def _():
    import math

    import matplotlib.pyplot as plt
    import matplotlib.ticker as ticker
    import numpy as np
    import plotly.express as px
    import seaborn as sns

    return math, np, plt, px, sns, ticker


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Generate data
    """)
    return


@app.cell
def _(math, np):
    lower_boundary = -math.pi
    upper_boundary = math.pi
    x = np.arange(lower_boundary, upper_boundary, 0.01)
    y = np.sin(x)
    return x, y


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Plot data using matplotlib
    """)
    return


@app.cell
def _(format_pi, np, plt, ticker, x, y):
    fig, ax1 = plt.subplots()

    # 1. Move left and bottom spines to (0, 0)
    ax1.spines['left'].set_position('zero')
    ax1.spines['bottom'].set_position('zero')

    # 2. Hide the top and right spines
    ax1.spines['right'].set_color('none')
    ax1.spines['top'].set_color('none')

    ax1.set_ylabel('sin(x)', loc='top')
    ax1.set_xlabel('x (radians)', loc='right')
    ax1.set_title('Sine function', loc='left')

    # 2. Set tick positions at multiples of pi/2
    ax1.xaxis.set_major_locator(ticker.MultipleLocator(base=np.pi / 2))
    ax1.xaxis.set_major_formatter(ticker.FuncFormatter(format_pi))

    ax1.tick_params(axis='x', labelsize=14)
    ax1.tick_params(axis='y', labelsize=12)

    ax1.plot(x, y)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Plot data using plotly
    """)
    return


@app.cell
def _(np, px, x, y):
    # Final formatting provided by AI Overview by Google

    fig_plotly = px.line(
        x=x,
        y=y,
        title='Sine function',
        template='simple_white',
    )

    # 1. Refine curve thickness and hover display
    fig_plotly.update_traces(
        line=dict(width=2.5),
        hovertemplate='x: %{x:.2f} rad<br>Sin(x): %{y:.2f}<extra></extra>',
    )

    # 2. Configure crossing axes, π ticks, faint grid, and margins
    fig_plotly.update_layout(
        title=dict(x=0.5, xanchor='center'),
        margin=dict(r=85, t=70),  # Prevents 'x(radians)' and 'Sin(x)' from clipping
        xaxis=dict(
            title=None,
            range=[min(x) - 0.3, max(x) + 0.3],
            zeroline=True,
            zerolinecolor='black',
            zerolinewidth=1.5,
            showline=False,
            anchor='free',
            position=0.5,
            showgrid=True,
            gridcolor='#EEEEEE',
            tickmode='array',
            tickvals=[
                -2 * np.pi,
                -1.5 * np.pi,
                -np.pi,
                -0.5 * np.pi,
                0.5 * np.pi,
                np.pi,
                1.5 * np.pi,
                2 * np.pi,
            ],
            ticktext=['-2π', '-3π/2', '-π', '-π/2', 'π/2', 'π', '3π/2', '2π'],
        ),
        yaxis=dict(
            title=None,
            range=[-1.15, 1.15],  # Keeps y=0 locked at position=0.5 with peak padding
            zeroline=True,
            zerolinecolor='black',
            zerolinewidth=1.5,
            showline=False,
            anchor='free',
            position=0.5,
            showgrid=True,
            gridcolor='#EEEEEE',
            tickmode='array',
            tickvals=[-1, -0.5, 0.5, 1],  # Skips 0 so it doesn't collide with the X-axis
        ),
    )

    # 3. Place 'x(radians)' cleanly at the right tip of the X-axis
    fig_plotly.add_annotation(
        x=max(x) + 0.3,
        y=0,
        text='x(radians)',
        showarrow=False,
        xanchor='left',
        yanchor='middle',
        xshift=6,
        font=dict(size=13, color='black'),
    )

    # 4. Place 'Sin(x)' cleanly at the top tip of the Y-axis
    fig_plotly.add_annotation(
        x=0,
        y=1.15,
        text='Sin(x)',
        showarrow=False,
        xanchor='center',
        yanchor='bottom',
        yshift=6,
        font=dict(size=13, color='black'),
    )

    fig_plotly
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Plotting data using seaborn
    """)
    return


@app.cell
def _(np, plt, sns, ticker, x, y):
    # Final formatting provided by AI Overview by Google
    fig_seaborn, ax = plt.subplots(figsize=(10, 5))

    # Plot sine wave
    sns.lineplot(x=x, y=y, ax=ax, color='#2563eb', linewidth=2.5)

    # Move axes to origin
    ax.spines['left'].set_position(('data', 0))
    ax.spines['bottom'].set_position(('data', 0))

    # Hide unnecessary spines
    ax.spines['right'].set_visible(False)
    ax.spines['top'].set_visible(False)

    # Style axes
    ax.spines['left'].set_linewidth(1.2)
    ax.spines['bottom'].set_linewidth(1.2)
    ax.spines['left'].set_color('#374151')
    ax.spines['bottom'].set_color('#374151')

    # Axis labels
    ax.set_xlabel('x (radians)', fontsize=12)
    ax.set_ylabel('sin(x)', fontsize=12, rotation=0)

    # Position labels near axis ends
    ax.xaxis.set_label_coords(1.02, 0.48)
    ax.yaxis.set_label_coords(0.48, 1.02)

    # Mathematical tick formatting
    ax.xaxis.set_major_locator(ticker.MultipleLocator(np.pi / 2))

    ax.xaxis.set_major_formatter(
        ticker.FuncFormatter(
            lambda value, pos: '0' if np.isclose(value, 0) else rf'${value / np.pi:g}\pi$'
        )
    )

    # Grid
    ax.grid(True, linestyle='--', linewidth=0.6, alpha=0.35)

    # Highlight origin
    ax.scatter(0, 0, color='#dc2626', s=35, zorder=5)

    # Title
    ax.set_title('Sine Function', fontsize=15, fontweight='bold', pad=20)

    plt.tight_layout()
    plt.show()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Auxiliary functions
    """)
    return


@app.cell
def _(np):
    # 3. Format tick labels as clean fractions of pi
    def format_pi(value, pos):
        # Find how many multiples of pi/2 this tick represents
        n = int(np.round(value / (np.pi / 2)))
        if n == 0:
            return '0'
        elif n == 1:
            return r'$\frac{\pi}{2}$'
        elif n == -1:
            return r'$-\frac{\pi}{2}$'
        elif n % 2 == 0:
            # Whole multiples of pi
            k = n // 2
            if k == 1:
                return r'$\pi$'
            elif k == -1:
                return r'$-\pi$'
            return rf'${k}\pi$'
        else:
            # Odd multiples of pi/2
            return rf'$\frac{{{n}\pi}}{{2}}$'

    return (format_pi,)


if __name__ == '__main__':
    app.run()
