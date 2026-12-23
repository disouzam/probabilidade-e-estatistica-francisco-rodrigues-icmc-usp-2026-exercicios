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

    return math, np, plt, ticker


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
