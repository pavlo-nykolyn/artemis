# Author: Pavlo Nykolyn
# Last modification date: 31/10/2025

"""
a simple Logger class
"""

import sys
from utility.timestamp.generation import generate_current_ts

class Logger :
   # default prefixes
   prefixes = {'inf' : '[INF]', # verbose information produced by a running program
               'wrn' : '[WARNING]',
               'err' : '[ERROR]', # program error
               'dbg' : '[DEBUG]',
               'no_prf' : ''
              }

   def __init__(self,
                stream=sys.stdout,
                end_ch='\n') :
      """
      ||**ATTRIBUTES**||
      stream -> an open output stream
      end_ch -> the character that will be added at the end of each message
      """
      self.stream = stream
      self.end_ch = end_ch

   def append(self,
              msg,
              pfx,
              f_ts=False,
              func_name='',
              module_name='') :
      """
      appends a message to the logging stream;
      ||**INPUT PARAMETERS**||
      msg -> the target message;
      pfx -> the message prefix;
      f_ts -> if set to True, a time-stamp will appear as the first message component
      func_name -> the name of the calling function;
      module_name -> the name of the module the calling function belongs to;
      ||**NOTES**||
      - if msg is not a string, this method does nothing;
      - if any other input parameter, that should reference a string, references an
        instance of another object type, the associated component will not become part
        of the log message
      """
      if (msg and
          type(msg) == str) :
         log_msg = ''
         if (pfx and
             type(pfx) == str) :
            log_msg += pfx + ' '
         if f_ts :
            log_msg += '{' + generate_current_ts() +  '} '
         if (module_name and
             type(module_name) == str) :
            log_msg += '[' + module_name + '] '
         if (func_name and
             type(func_name) == str) :
            log_msg += '[' + func_name + '] '
         log_msg += msg
         print(log_msg,
               end=self.end_ch,
               file=self.stream)
