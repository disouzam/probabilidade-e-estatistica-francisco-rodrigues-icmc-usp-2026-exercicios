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
    doors = [1, 2, 3]
    maximum_number_of_games = 2000
    replicate_trials = 5
    win_proportion_list = []  # armazena a fração de vitorias
    number_of_games_list = []  # armazena o numero de jogos

    max_games_to_try: np.ndarray = np.arange(10, maximum_number_of_games, 10)
    for current_max_games in max_games_to_try:
        games_to_play: np.ndarray = np.arange(0, current_max_games)
        for replicate_count in range(replicate_trials):
            number_of_wins = 0
            for _ in games_to_play:
                car_door = random.choice(doors)  # coloca o carro em uma porta
                user_choice_door = random.choice(doors)  # seleciona uma porta
                if car_door != user_choice_door:  # se carro não está na porta selecionada
                    # o apresendador irá abrir outra porta que tem o bode.
                    # Trocando a porta, ganha-se o carro.
                    number_of_wins = number_of_wins + 1
            win_proportion_list.append(number_of_wins / current_max_games)
            number_of_games_list.append(current_max_games)

            print('=' * 40)
            print(f'Replicate: {replicate_count + 1}')
            print(f'Proportion of wins: {win_proportion_list[-1]}')
            print(f'Number of games in last round: {number_of_games_list[-1]}')
            print('=' * 40, end='\n')

    plt.figure(figsize=(12, 8))
    plt.plot(number_of_games_list, win_proportion_list, 'ro', label='Simulação: Muda a porta')
    plt.axhline(y=2 / 3, color='blue', label='Prob. teórica com mudança de porta')
    plt.ylim(0, 1.05)
    plt.legend()
    plt.show(block=True)
    return


if __name__ == '__main__':
    app.run()
