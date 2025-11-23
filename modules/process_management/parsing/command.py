# Author: Pavlo Nykolyn
# Last modification date: 19/11/2025

"""
Defines the Command class. Its instances can be used
to model a command that spawns and executes a process
"""

import re
from utility.timestamp.generation import generate_current_difference, generate_milliseconds
from utility.logging.logger import Logger

class Command :
   supported_commands = ('free',
                         'uptime',
                         'restart_container.sh'
                        )
   ts_component = re.compile(r'[1-9][0-9]*|0') # the --pretty option may be a use case for this pattern

   def __init__(self,
                name,
                aLogger=None) :
      """
      ||**ATTRIBUTES**||
      name -> the command name;
      options -> a sequence of options;
      aLogger -> an instance of the Logger class;
      """
      self.name = name
      self.options = None
      self.aLogger = aLogger

   def update_options(self,
                      options) :
      """
      updates the command options. The source is a sequence
      """
      self.options = options

   def extract(self,
               lines) :
      """
      extracts target data from the lines that have been processed
      by the caller
      """
      pretty_output = {}
      if self.name == Command.supported_commands[0] :
         pass
      elif self.name == Command.supported_commands[1] :
         # a single line is expected
         try :
            if (self.options and
                '--since' in self.options) :
               pretty_output['duration'] = generate_current_difference(lines[0],
                                                                       self.aLogger)
            elif (self.options and
                  '--pretty' in self.options) :
               values = [int(element) for element in Command.ts_component.findall(lines[0])]
               pretty_output['duration'] = generate_milliseconds(values[0],
                                                                 values[1],
                                                                 aLogger)
            else :
               hay = lines[0].split(',', maxsplit=2) # the load averages are not included within the split
               components = [ needle.strip(' ') for needle in hay ]
               number_regExp = re.compile(r'([0-9]+,[0-9]+|[1-9][0-9]*|0)') # used to match load averages and number of users
               pretty_output['logged-in-users'] = number_regExp.match(components[1])[1]
               load_averages = number_regExp.findall(components[2])
               pretty_output['averages'] = { '1' : load_averages[0],
                                             '5' : load_averages[1],
                                            '15' : load_averages[2]
                                           }
         except TypeError :
            if self.aLogger :
               self.aLogger.append('raw data are not represented as a sequence',
                                   Logger.prefixes['err'],
                                   f_ts=True,
                                   func_name=Command.extract.__qualname__,
                                   module_name=__name__)
         except IndexError :
            if self.aLogger :
               self.aLogger.append('the number of either the lines returned by {} or the components extracted from them is not the expected one'.format(Command.supported_commands[1]),
                                   Logger.prefixes['err'],
                                   f_ts=True,
                                   func_name=Command.extract.__qualname__,
                                   module_name=__name__)            
      elif self.name == Command.supported_commands[2] :
         # at most two lines are expected
         if lines[0].find('[ERR]') == 0 :
            pretty_output['error'] = lines[0]
         elif lines[0] == lines[1] :
            pretty_output['status'] = 0
      return pretty_output
