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
    import random

    from plotly import express as px

    return px, random


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Random number generation
    """)
    return


@app.cell
def _(random):
    samples = 100
    upper_boundary = 1000

    # For pseudo-random but repetitive results
    # random.seed(42)

    # For pseudo-random but not repetitive results
    random.seed()

    sample_list = []
    for _ in range(0, samples):
        cur_sample = random.randint(1, upper_boundary)
        sample_list.append(cur_sample)
    return sample_list, upper_boundary


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Histogram
    """)
    return


@app.cell
def _(px, sample_list, upper_boundary):
    fig = px.histogram(sample_list, title='Random numbers')
    fig.update_traces(texttemplate='%{y}', textposition='outside')
    fig.update_traces(
        xbins=dict(
            start=0,  # Lower boundary
            end=upper_boundary,  # Upper boundary
            size=50,  # Bin width
        ),
        textposition='outside',
    )
    fig.update_layout(xaxis_title='Integer Numbers', yaxis_title='Frequency', bargap=0.05)
    fig.update_layout(showlegend=False)
    fig.show()
    return


if __name__ == '__main__':
    app.run()
