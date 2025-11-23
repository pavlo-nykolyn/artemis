# Author: Pavlo Nykolyn
# Last modification date: 09/11/2025

"""
a simple test suite for behaviour provided by artemis
"""

from utility.string.manipulator import inhibit_rep
from utility.logging.logger import Logger

aLogger = Logger()

hay = 'Eoforth     is  a member   of Sigmar\'s    retinue'

# repetition inhibition
result = inhibit_rep(hay,
                     ' ')
aLogger.append('the transformed string is "{}"'.format(result),
               Logger.prefixes['dbg'],
               f_ts=True)
