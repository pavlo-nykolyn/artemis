# Author: Pavlo Nykolyn
# Last modification date: 20/11/2025

"""
Collects useful functions that perform checks on various TCP/IP parameters
"""

from utility.generic.ch_seq_utils import str_to_int_chk

port_types = ('system',
              'registered',
              'dynamic')

# system port bounds
min_system_port = 0
max_system_port = 1023
# registered port bounds
min_registered_port = 1024
max_registered_port = 49151
# dynamic port bounds
min_dynamic_port = 49152
max_dynamic_port = 65535

def chk_port(ch_seq) :
   """
   does the character sequence represents a TCP port?
   ||**RETURN VALUE**||
   returns a two-element tuple:
           - the first element is a boolean value (the check result);
           - the second element is the port type. It can be one of the
             following values :
             + system
             + registered
             + dynamic
   """
   value = str_to_int_chk(ch_seq)
   port_type = None
   f_check = True # assuming a successful check
   if (not value or
       value < 0) :
      f_check = False
   elif (value >= min_system_port and
         value <= max_system_port) :
      port_type = port_types[0]
   elif (value >= min_registered_port and
         value <= max_registered_port) :
      port_type = port_types[1]
   elif (value >= min_dynamic_port and
         value <= max_dynamic_port) :
      port_type = port_types[2]
   return f_check, port_type
