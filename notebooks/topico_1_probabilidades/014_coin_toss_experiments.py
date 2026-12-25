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
    from datetime import datetime

    import matplotlib.pyplot as plt
    import numpy as np
    import pandas as pd
    import plotly.graph_objects as go
    from numpy.typing import NDArray
    from plotly import express as px

    return NDArray, datetime, go, np, pd, plt, px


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

            for r in range(0, self.repetitions):
                print(
                    f'Running repetion {r + 1} for {self.launches} launches...',
                    end='\r',
                    flush=True,
                )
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
    first_launch_test = CoinToss(launches=10, repetitions=1000, seed=2026)

    first_launch_test.run_experiment()
    mean_first_launch_test, std_dev_first_launch_test, raw_results_first_launch_test = (
        first_launch_test.get_results()
    )
    print(f'{mean_first_launch_test=:.4f}, {std_dev_first_launch_test=:.4f}')
    return (
        mean_first_launch_test,
        raw_results_first_launch_test,
        std_dev_first_launch_test,
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Histogram of first launch tests
    """)
    return


@app.cell
def _(
    mean_first_launch_test,
    px,
    raw_results_first_launch_test,
    std_dev_first_launch_test,
):
    upper_boundary = 1
    fig = px.histogram(
        raw_results_first_launch_test,
        title='First Launch test with 10 launches and 1000 repetitions',
    )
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
        xaxis_title='Frequency of heads', yaxis_title='Frequency in 1000 repetitions', bargap=0.01
    )
    fig.update_layout(showlegend=False)

    fig.add_vline(
        x=mean_first_launch_test,
        line_dash='dash',
        line_color='red',
        line_width=2,
        annotation_text=f'Mean = {mean_first_launch_test:.4f}',
        annotation_position='top right',
        annotation_font_color='red',
        annotation_font_size=12,
    )

    # Standard deviation interval
    fig.add_vrect(
        x0=mean_first_launch_test - std_dev_first_launch_test,
        x1=mean_first_launch_test + std_dev_first_launch_test,
        fillcolor='green',
        opacity=0.2,
        line_width=0,
        annotation_text=f'±1σ = {std_dev_first_launch_test:.2f}',
        annotation_position='top left',
    )

    fig.show()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Simulation over a range of launch numbers (10 to 1000)
    """)
    return


@app.cell
def _(CoinToss, datetime):
    min_launches = 10
    max_launches = 1000
    repetitions = 1000
    seed = 2026

    reference_date = datetime.now()
    reference_date_str = reference_date.strftime('%Y-%m-%d-%H-%M-%S-%f')

    with open(f'{reference_date_str}_metadata.txt', 'w') as f:
        f.write(f'Reference date={reference_date_str}\n')
        f.write(f'min_launches={min_launches}\n')
        f.write(f'max_launches={max_launches}\n')
        f.write(f'repetitions={repetitions}\n')
        f.write(f'seed={seed}\n')

    csv_file_name = f'{reference_date_str}_results.csv'

    with open(csv_file_name, 'w') as f:
        f.write('Launches,Mean,StdDev,RawResults\n')

    for launches in range(min_launches, max_launches + 1):
        if launches == min_launches:
            print(f'Running experiments for {launches} launches...')
        else:
            print(f'\033[1ARunning experiments for {launches} launches...')
        coin_toss = CoinToss(launches=launches, repetitions=repetitions, seed=seed)
        coin_toss.run_experiment()
        mean, std_dev, raw_results = coin_toss.get_results()
        with open(f'{reference_date_str}_results.csv', 'a') as f:
            f.write(f'{launches},{mean},{std_dev},"{raw_results}"\n')
    return (csv_file_name,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Analysis
    """)
    return


@app.cell
def _(csv_file_name, pd):
    df = pd.read_csv(csv_file_name)
    return (df,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Mean over launches
    """)
    return


@app.cell
def _(df, go, np):
    launches_for_chart = df['Launches'].to_numpy()
    mean_for_chart = df['Mean'].to_numpy()
    std_for_chart = df['StdDev'].to_numpy()

    fig_mean = go.Figure()

    # Shaded area: mean ± standard deviation
    fig_mean.add_trace(
        go.Scatter(
            x=np.concatenate([launches_for_chart, launches_for_chart[::-1]]),
            y=np.concatenate(
                [mean_for_chart + std_for_chart, (mean_for_chart - std_for_chart)[::-1]]
            ),
            fill='toself',
            fillcolor='rgba(0, 100, 255, 0.2)',
            line=dict(width=0),
            name='±1 Standard Deviation',
            hoverinfo='skip',
        )
    )

    # Mean line
    fig_mean.add_trace(
        go.Scatter(
            x=launches_for_chart,
            y=mean_for_chart,
            mode='lines',
            line=dict(color='blue', width=2),
            name='Mean',
        )
    )

    fig_mean.update_layout(
        template='simple_white',
        xaxis=dict(title='Launches', range=[0, 1000]),
        yaxis=dict(title='Mean of proportion of heads in coin tosses', range=[0.3, 0.7]),
    )

    fig_mean.show()
    return


@app.cell
def _(df, px):
    fig_std_dev = px.line(x=df['Launches'], y=df['StdDev'])

    fig_std_dev.update_layout(
        template='simple_white',
        xaxis=dict(title='Launches', range=[0, 1000]),
        yaxis=dict(
            title='Standard Deviation around the mean of proportion of heads in coin tosses',
            range=[0, 0.2],
        ),
    )
    fig_std_dev.show()
    return


if __name__ == '__main__':
    app.run()
