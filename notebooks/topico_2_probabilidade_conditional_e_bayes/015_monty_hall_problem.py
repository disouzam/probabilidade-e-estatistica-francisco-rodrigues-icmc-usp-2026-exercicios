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

    import numpy as np
    import plotly.graph_objects as go

    return go, np, random, seed


@app.cell
def _(np, random, seed):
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
    return number_of_games_list, win_proportion_list


@app.cell
def _(go, number_of_games_list, win_proportion_list):
    fig = go.Figure()

    # Simulation results
    fig.add_trace(
        go.Scatter(
            x=number_of_games_list,
            y=win_proportion_list,
            mode='markers',
            name='Simulation (switch doors)',
            marker=dict(color='#E45756', size=7, opacity=0.75, line=dict(color='white', width=0.5)),
            hovertemplate=(
                '<b>Number of games:</b> %{x:,}<br>'
                '<b>Winning proportion:</b> %{y:.2%}'
                '<extra></extra>'
            ),
        )
    )

    # Theoretical probability
    fig.add_trace(
        go.Scatter(
            x=[min(number_of_games_list), max(number_of_games_list)],
            y=[2 / 3, 2 / 3],
            mode='lines',
            name='Theoretical probability (66.67%)',
            line=dict(color='#2563EB', width=2.5),
            hovertemplate=('<b>Theoretical probability:</b> 66.67%<extra></extra>'),
        )
    )

    # Layout
    fig.update_layout(
        title=dict(
            text=(
                '<b>Monty Hall Problem</b>'
                '<br><sup>Simulated vs. theoretical winning probability'
                ' when switching doors</sup>'
            ),
            x=0.5,
            xanchor='center',
            font=dict(size=22, color='#1F2937'),
        ),
        xaxis=dict(
            title='Number of games',
            showgrid=True,
            range=[0, 2000],
            gridcolor='#E5E7EB',
            zeroline=False,
            showline=True,
            linecolor='#000',
            tickformat=',d',
            ticks='outside',
        ),
        yaxis=dict(
            title='Winning probability',
            range=[0, 1.05],
            tickformat='.0%',
            dtick=0.1,
            showgrid=True,
            gridcolor='#E5E7EB',
            zeroline=False,
            showline=True,
            linecolor='#000',
            ticks='outside',
        ),
        legend=dict(
            orientation='h',
            yanchor='bottom',
            y=1.02,
            xanchor='center',
            x=0.5,
            bgcolor='rgba(0,0,0,0)',
        ),
        template='plotly_white',
        width=800,
        height=600,
        margin=dict(l=80, r=40, t=130, b=80),
        font=dict(family='Arial', size=14, color='#374151'),
        hovermode='closest',
        plot_bgcolor='white',
        paper_bgcolor='white',
    )

    fig.show()
    return


if __name__ == '__main__':
    app.run()
