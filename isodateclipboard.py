#! /usr/bin/env python3

""" titlecaseclipboard.py
Usage:
    - First way:  titlecaseclipboard.py this is the sentence
        Writes to standard output: This Is the Sentence
    - Second way: titlecaseclipboard.py
        Takes the text in the clipboard (if any), converts it to
        smart title case, copies it back to the clipboard,
        and writes it to standard output.
"""

import sys
import pyperclip
from datetime import datetime
import re

# -------------------------------------------------------------------
def main():
    """ Main function. """
 
    mydatetime = datetime.today().isoformat(" ")
    mydate = mydatetime.split()[0]

    pyperclip.copy(mydate)

    print(mydate, file=sys.stdout)


# -----------------------------------------------------------------
if __name__ == '__main__':
    main()
