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
    import numpy as np

    return math, np, plt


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
    # Plot data
    """)
    return


@app.cell
def _(plt, x, y):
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

    ax1.plot(x, y)
    return


if __name__ == '__main__':
    app.run()
