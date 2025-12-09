# Author: Pavlo Nykolyn
# Last modification date: 09/12/2025

"""
Defines the Initializer class. Its instance initializes an external
processes and collects its output
"""

import subprocess
import os
import errno
from process_management.parsing.command import Command
from utility.string.manipulator import concatenate
from utility.logging.logger import Logger

class Initializer :

   def __init__(self,
                aCommand,
                use_shell=False,
                executable_dir=None,
                aLogger=None) :
      """
      ||**ATTRIBUTES**||
      aCommand -> an instance of the Command class;
      use_shell -> uses the underlying system shell for command execution;
      current_environment -> the state of the environment at instance creation time;
      aLogger -> an instance of the Logger class
      """
      self.aCommand = aCommand
      self.use_shell = use_shell
      self.executable_dir = executable_dir
      self.current_environment = os.environ
      # if the LANGUAGE environment variable is defined. It is forced to the English language. Such
      # measure eases further processing
      if 'LANGUAGE' in self.current_environment :
         self.current_environment['LANGUAGE'] = 'en'
      # updating PATH
      if (executable_dir and
          'PATH' in self.current_environment) :
         self.current_environment['PATH'] = executable_dir + ':' + self.current_environment['PATH']
      self.aLogger = aLogger

   def update_environment(self,
                          **pairs) :
      """
      updates the current environment of the command
      """
      for key in pairs :
         self.current_environment[key] = pairs[key]

   def invoke(self) :
      """
      attempts the invocation of the instance command
      ||**RETURN VALUE**||
      a two-element tuple:
      - [0] the response encoded as a string;
      - [1] the return code of the invoked command;
      if command execution is unsuccessful, the response may be an empty string. Additional
      information can be guessed from the return code
      """
      answer = ''
      command_return_code = 0
      # the command has to be supported
      if self.aCommand.name not in Command.supported_commands :
         if self.aLogger :
            self.aLogger.append('{} is not a supported command'.format(self.aCommand.name),
                                Logger.prefixes['err'],
                                f_ts=True,
                                func_name=Initializer.invoke.__qualname__,
                                module_name=__name__)
      else :
         # sequence
         process_tokens = [self.aCommand.name] + self.aCommand.options
         # string form
         invocation_string = ''
         for processed_token in concatenate(process_tokens,
                                            ' ') :
            invocation_string += processed_token
         invocation_string = invocation_string[:-1]
         # the process command invocation
         command_invocation = process_tokens
         if self.use_shell :
            command_invocation = invocation_string
         # providing a visual indicator for the option string
         if self.aLogger :
            self.aLogger.append('the invocation string is : "{}"'.format(invocation_string),
                                Logger.prefixes['inf'],
                                f_ts=True,
                                func_name=Initializer.invoke.__qualname__,
                                module_name=__name__)
         try :
            response = subprocess.run(command_invocation,
                                      capture_output=True,
                                      text=True,
                                      shell=self.use_shell,
                                      env=self.current_environment)
            if response.stderr :
               # I do prefer to show the standard error stream and then launch the exception
               if self.aLogger :
                  self.aLogger.append('[stderr] {}'.format(response.stderr),
                                      Logger.prefixes['wrn'],
                                      f_ts=True,
                                      func_name=Initializer.invoke.__qualname__,
                                      module_name=__name__)
               response.check_returncode()
         except subprocess.CalledProcessError as CalledProcessError :
            if self.aLogger :
               self.aLogger.append('{} returned code {}'.format(CalledProcessError.cmd,
                                                                CalledProcessError.returncode),
                                   Logger.prefixes['wrn'],
                                   f_ts=True,
                                   func_name=Initializer.invoke.__qualname__,
                                   module_name=__name__)
            command_return_code = CalledProcessError.returncode
         except FileNotFoundError :
            if self.aLogger :
               self.aLogger.append('{} has not been found within {}'.format(self.aCommand.name,
                                                                            os.getenv('PWD')),
                                   Logger.prefixes['wrn'],
                                   f_ts=True,
                                   func_name=Initializer.invoke.__qualname__,
                                   module_name=__name__)
            command_return_code = errno.ENOENT
         else :
            answer = response.stdout
      return answer, command_return_code
