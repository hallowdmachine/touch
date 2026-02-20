#!/usr/bin/env python3
# touch.py: touch a file, creating directories as needed

import argparse
from os import path, makedirs, stat, utime
from time import time

def touch():
    desc = 'touch a file, creating directories as needed'

    parser = argparse.ArgumentParser(description=desc)
    parser.add_argument('files', nargs='*', help='file(s) to touch')
    files = parser.parse_args()

    if len(files.files) == 0:
        print('missing file operand')
    else:
        filenames = files.files

        for filename in filenames:
            file = path.split(filename)

            if file[0]:
                if not path.exists(file[0]):
                    try:
                        makedirs(file[0])
                    except OSError:
                        print(f'Error: {OSError}')

            try:
                with open(filename, 'a') as f:
                    utime(filename)
            except OSError:
                print(f'Error: {OSError}')

if __name__ == '__main__':
    touch()
