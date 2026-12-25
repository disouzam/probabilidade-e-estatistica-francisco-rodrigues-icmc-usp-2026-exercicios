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
    from random import seed

    import matplotlib
    import numpy as np
    from matplotlib import pyplot as plt

    print(matplotlib.__version__)
    return np, plt, random, seed


@app.cell
def _(np, plt, random, seed):
    seed(100)

    # Code modified from https://github.com/prof-francisco-rodrigues/simulacao/blob/master/Monty-Hall.ipynb
    portas = [1, 2, 3]
    Nmax = 2000
    P = []  # armazena a fração de vitorias
    vN = []  # armazena o numero de jogos

    for N in np.arange(1, Nmax, 10):
        vitoria = 0
        derrota = 0
        for i in range(0, N):
            C = random.choice(portas)  # coloca o carro em uma porta
            X = random.choice(portas)  # seleciona uma porta
            if C != X:  # se carro não está na porta selecionada
                # o apresendador irá abrir outra porta que tem o bode.
                # Trocando a porta, ganha-se o carro.
                vitoria = vitoria + 1
        P.append(vitoria / N)
        vN.append(N)

    plt.figure(figsize=(12, 8))
    plt.plot(vN, P, 'ro-', label='Simulação: Muda a porta')
    plt.axhline(y=2 / 3, color='blue', label='Prob. teórica com mudança de porta')
    plt.ylim(0, 1.05)
    plt.legend()
    plt.show(block=True)
    return


if __name__ == '__main__':
    app.run()
