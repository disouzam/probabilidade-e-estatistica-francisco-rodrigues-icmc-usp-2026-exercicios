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
    import matplotlib.pyplot as plt
    import numpy as np
    from numpy.typing import NDArray
    from plotly import express as px

    return NDArray, np, plt, px


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Coin toss simulations

    By Professor Francisco Rodrigues (ICMC-USP)
    """)
    return


@app.cell
def _(np, plt):
    # Code from Professor Francisco Rodrigues (ICMC-USP) with minor adaptations
    # (seed and explicit axis limits)

    np.random.seed(42)  # Added a seed to get repeated pseudo-random results

    moeda = ['cara', 'coroa']
    p = 0.5
    lcaras = []
    ln = []
    for n in range(1, 1000):
        ncaras = 0
        for _ in range(0, n):
            face = np.random.choice(moeda)
            if face == 'cara':
                ncaras = ncaras + 1
        fa = ncaras / n
        lcaras.append(fa)
        ln.append(n)
    plt.plot(ln, lcaras)
    plt.axhline(y=p, color='r', linestyle='-')
    plt.xlabel('Número de lançamentos')
    plt.ylabel('Frequência de caras')

    plt.xlim(0, 1000)
    plt.ylim(0, 1)

    plt.show()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Running repeated coin toss simulations
    ## for the same number of launches

    The idea here is to observe the dispersion of results in
    small number of launches (e.g. 10 launches) compared to a large number of launches
    (e.g. 1000 launches)
    """)
    return


@app.cell
def _(NDArray, np):
    class CoinToss:
        coin = ['head', 'tail']
        repetition_results = []

        def __init__(self, launches: int, repetitions: int, seed: int | None = None):
            self.launches = launches
            self.repetitions = repetitions
            self.seed: int | None = seed

        def run_experiment(self):
            self.repetition_results = []

            if self.seed is None:
                np.random.seed(self.seed)

            for _ in range(0, self.repetitions):
                head_results = 0
                for _ in range(0, self.launches):
                    result = np.random.choice(self.coin)
                    if result == 'head':
                        head_results += 1
                head_frequency = head_results / self.launches
                self.repetition_results.append(head_frequency)

        def get_results(self):
            results_array: NDArray = np.array(self.repetition_results)
            mean = results_array.mean()
            std_dev = results_array.std()

            return mean, std_dev, self.repetition_results

    return (CoinToss,)


@app.cell
def _(CoinToss):
    first_launch_test = CoinToss(launches=10, repetitions=1000)

    first_launch_test.run_experiment()
    mean, std_dev, raw_results = first_launch_test.get_results()
    print(f'{mean=:.4f}, {std_dev=:.4f}')
    return (raw_results,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Histogram of first launch tests
    """)
    return


@app.cell
def _(px, raw_results):
    upper_boundary = 1
    fig = px.histogram(raw_results, title='First Launch test with 10 launches and 1000 repetitions')
    fig.update_traces(texttemplate='%{y}', textposition='outside')
    fig.update_traces(
        xbins=dict(
            start=0,  # Lower boundary
            end=upper_boundary,  # Upper boundary
            size=0.1,  # Bin width
        ),
        textposition='outside',
    )
    fig.update_layout(
        xaxis_title='Frequency of heads', yaxis_title='Frequency in 1000 repetitions', bargap=0.05
    )
    fig.update_layout(showlegend=False)
    fig.show()
    return


if __name__ == '__main__':
    app.run()
