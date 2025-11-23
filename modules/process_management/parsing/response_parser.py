# Author: Pavlo Nykolyn
# Last modification date: 12/11/2025

"""
Defines the Response_parser class. It is used to parse the
responses of specific commands
"""

from process_management.parsing.command import Command
from utility.string.manipulator import inhibit_rep

class Response_parser(Command) :

   def parse(self,
             answer) :
      """
      attempts to parse the given answer
      """
      lines = answer.splitlines()
      lines = [ inhibit_rep(line, ' ') for line in lines if line != '' ]
      return self.extract(lines)
      
