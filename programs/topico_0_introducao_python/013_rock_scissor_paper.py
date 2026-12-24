"""
Emulate the Rock-Scissor-Paper game
"""

import random
import sys

ROCK = 'rock'
SCISSOR = 'scissor'
PAPER = 'paper'

WIN_VALUE = 'win'
LOSE = 'lose'
DRAW = 'draw'

QUIT = 'Quit'


def main() -> dict[str, int]:
    print('Welcome to the Rock-Scissor-Paper game!')
    prompt_message = 'Please enter your choice:'
    prompt_message += f' {ROCK.lower()}({ROCK.lower()[0]}), '
    prompt_message += f' {SCISSOR.lower()}({SCISSOR.lower()[0]}), '
    prompt_message += (
        f'or {PAPER.lower()}({PAPER.lower()[0]}) or {{QUIT.lower()[0]}} to {QUIT.lower()}.\n'
    )
    input_str = input(prompt_message)

    results = {WIN_VALUE: 0, LOSE: 0, DRAW: 0}
    choices = [ROCK, SCISSOR, PAPER]

    while input_str.lower() != QUIT.lower()[0]:
        if input_str.lower() in [
            ROCK,
            ROCK.lower()[0],
            SCISSOR,
            SCISSOR.lower()[0],
            PAPER,
            PAPER.lower()[0],
        ]:
            if input_str.lower() in [ROCK, ROCK.lower()[0]]:
                player_choice = ROCK
            elif input_str.lower() in [SCISSOR, SCISSOR.lower()[0]]:
                player_choice = SCISSOR
            else:
                player_choice = PAPER

            print(f'You chose "{player_choice}"')

            computer_choice = random.choice(choices)
            print(f'Computer chose "{computer_choice}"')

            if player_choice == computer_choice:
                results[DRAW] += 1
                print("It's a draw!")
            elif (
                (player_choice == ROCK and computer_choice == SCISSOR)
                or (player_choice == SCISSOR and computer_choice == PAPER)
                or (player_choice == PAPER and computer_choice == ROCK)
            ):
                results[WIN_VALUE] += 1
                print('You win!')
            else:
                results[LOSE] += 1
                print('You lose!')
        else:
            print('Invalid choice.')
        input_str = input(prompt_message)
    return results


if __name__ == '__main__':
    result = main()
    print('\n\n')
    print('=' * 20)
    print('Game results:')
    for key, value in result.items():
        print(f'{key}: {value}')
    print('=' * 20)
    sys.exit(0)
