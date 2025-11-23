# Author: Pavlo Nykolyn
# Last modification date: 09/11/2025

"""
collects functions that can be used to manipulate strings
"""

def concatenate(tokens,
                delimiter=' ') :
   """
   concatenates the tokens by separating them with the given delimiter
   sequence;
   ||**INPUT PARAMETERS**||
   tokens -> a sequence of strings;
   delimiter -> the delimiting sequence;
   ||**RETURN VALUE**||
   returns the current concatenation token
   """
   for token in tokens :
      yield token + delimiter

def inhibit_rep(target,
                needle) :
   """
   adjusts the content of a string in order to prevent the appearance of
   adjacent occurences of a given character;
   ||**INPUT PARAMETERS**||
   target -> the string interested by the modification;
   ch -> target character;
   """
   previous = None
   new_string = ''
   for ch in target :
      if (ch != needle or
          previous != needle) :
         new_string += ch
      previous = ch
   return new_string
