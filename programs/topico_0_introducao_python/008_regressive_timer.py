"""
Regressive timer that counts down from a specified time
"""

import argparse
import sys
from datetime import datetime, timedelta
from sys import argv


def main() -> None:
    parser = argparse.ArgumentParser(
        description='Regressive timer that counts down from a specified time'
    )

    parser.add_argument('time', type=str, help='Time for the regressive timer (format: HH:MM:SS)')

    filtered_args = [arg for arg in argv[1:] if len(arg) > 0]
    parsed_args = parser.parse_args(filtered_args)

    time_str = parsed_args.time
    # Validate time format
    if time_str.count(':') != 2:
        print('Invalid time format. Expected HH:MM:SS')
        sys.exit(1)

    hours, minutes, seconds = time_str.split(':')
    if not (hours.isdigit() and minutes.isdigit() and seconds.isdigit()):
        print('Invalid time format. Expected HH:MM:SS')
        sys.exit(1)

    hours = int(hours)
    minutes = int(minutes)
    seconds = int(seconds)
    if hours < 0 or minutes < 0 or minutes >= 60 or seconds < 0 or seconds >= 60:
        print('Invalid time format. Expected HH:MM:SS')
        sys.exit(1)

    start_time = datetime.now()
    print(f'Regressive timer set for: {time_str}')
    end_time = start_time + timedelta(hours=hours, minutes=minutes, seconds=seconds)
    print(f'Timer will end at: {end_time}')

    while datetime.now() < end_time:
        remaining_time = end_time - datetime.now()
        print(f'Time remaining: {remaining_time}', end='\r')
    print('\nTimer ended. Current time:', datetime.now())


if __name__ == '__main__':
    main()
    sys.exit(0)
