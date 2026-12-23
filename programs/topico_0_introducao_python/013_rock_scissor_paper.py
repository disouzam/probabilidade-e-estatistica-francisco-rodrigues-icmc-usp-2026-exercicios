"""
Emulate the Rock-Scissor-Paper game
"""

import random
import sys


def main() -> dict[str, int]:
    print('Welcome to the Rock-Scissor-Paper game!')
    prompt_message = 'Please enter your choice: rock(r), scissor(s), or paper(p) or q to quit.\n'
    input_str = input(prompt_message)

    results = {'win': 0, 'lose': 0, 'draw': 0}
    choices = ['rock', 'scissor', 'paper']

    while input_str.lower() != 'q':
        if input_str.lower() in ['rock', 'r', 'scissor', 's', 'paper', 'p']:
            if input_str.lower() in ['rock', 'r']:
                player_choice = 'rock'
            elif input_str.lower() in ['scissor', 's']:
                player_choice = 'scissor'
            else:
                player_choice = 'paper'

            print(f'You chose "{player_choice}"')

            computer_choice = random.choice(choices)
            print(f'Computer chose "{computer_choice}"')

            if player_choice == computer_choice:
                results['draw'] += 1
                print("It's a draw!")
            elif (
                (player_choice == 'rock' and computer_choice == 'scissor')
                or (player_choice == 'scissor' and computer_choice == 'paper')
                or (player_choice == 'paper' and computer_choice == 'rock')
            ):
                results['win'] += 1
                print('You win!')
            else:
                results['lose'] += 1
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
