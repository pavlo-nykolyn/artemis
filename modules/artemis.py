# Author: Pavlo Nykolyn
# Last modification date: 18/11/2025

"""
Provides an interface to a series of Linux-based utilities that show how machine resources
are used.
Currently, the following utilities are supported:
- free;
- uptime;
- restart_container.sh
"""

import argparse
from process_management.initializer import Initializer
from process_management.parsing.response_parser import Response_parser
from utility.logging.logger import Logger

aParser = argparse.ArgumentParser(prog='artemis',
                                  description='a wrapper for command execution',
                                  prefix_chars='_')

options = ({'CLI-ID' : None,
            'Namespace-ID' : 'command_name',
            'description' : 'the name of the command that is to be executed'},
           {'CLI-ID' : '__command-options',
            'Namespace-ID' : 'command_options',
            'description' : 'a sequence of options'},
           {'CLI-ID' : '__executable-directory',
            'Namespace-ID' : 'executable_directory',
            'description' : 'the directory containing the given executable'},
           {'CLI-ID' : '__use-shell',
            'Namespace-ID' : 'use_shell',
            'description' : 'indicates that the underlying system shell is to be used to execute the command'}
          )

aParser.add_argument(options[0]['Namespace-ID'],
                     action='store',
                     type=str,
                     help=options[0]['description'])
aParser.add_argument(options[1]['CLI-ID'],
                     action='store',
                     nargs='+',
                     type=str,
                     default=[],
                     dest=options[1]['Namespace-ID'],
                     help=options[1]['description'])
aParser.add_argument(options[2]['CLI-ID'],
                     action='store',
                     nargs='?',
                     type=str,
                     default='',
                     dest=options[2]['Namespace-ID'],
                     help=options[2]['description'])
aParser.add_argument(options[3]['CLI-ID'],
                     action='store_true',
                     default=False,
                     dest=options[3]['Namespace-ID'],
                     help=options[3]['description'])

input_arguments = vars(aParser.parse_args())

aLogger = Logger()

aParser = Response_parser(input_arguments[options[0]['Namespace-ID']],
                          aLogger=aLogger)
aParser.update_options(input_arguments[options[1]['Namespace-ID']])
anInitializer = Initializer(aParser,
                            use_shell=input_arguments[options[3]['Namespace-ID']],
                            executable_dir=input_arguments[options[2]['Namespace-ID']],
                            aLogger=aLogger)
answer, return_code = anInitializer.invoke()

processed_data = {}
if (answer and
    return_code == 0) :
   processed_data = aParser.parse(answer)

print('{} is the return code\n{}'.format(return_code, processed_data))
