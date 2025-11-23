# Author: Pavlo Nykolyn
# Last modification date: 08/06/2025

"""
Collects useful functions that manipulate character sequences
"""

arab_digits = '0123456789'
upper_Lat_letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
lower_Lat_letters = 'abcdefghijklmnopqrstuvwxyz'

def chk_pos_int(ch_seq) :
   """
   If the characters of the input sequence define a positive integer, its
   amount of Arab digits will be returned
   ||**INPUT PARAMETER**||
   ch_seq -> the target string;
   ||**RETURN VALUE**||
   returns the sequence length. Zero will be returned if the sequence is not
           a positive integer
   """
   sz = 0
   if ch_seq.isdigit() :
      sz = len(ch_seq)
   return sz

def chk_int(ch_seq) :
   """
   If the characters of the input sequence define an integer, its
   amount of Arab digits will be returned
   ||**INPUT PARAMETER**||
   ch_seq -> the target string;
   ||**RETURN VALUE**||
   returns the sequence length. Zero will be returned if the sequence is not
           an integer
   """
   sz = 0
   is_negative = False
   if ch_seq[0] == '-' :
      is_negative = True
      ch_seq = ch_seq[1:] # skipping the sign
   if ch_seq.isdigit() :
      sz = len(ch_seq)
   return sz

def chk_float(ch_seq) :
   """
   Retrieves the position of the first character that does not belong to a
   floating point number.
   The latter is made of two sequences of contiguous Arab digits separated
   by a single dot;
   ||**INPUT PARAMETER**||
   ch_seq -> the target string;
   ||**RETURN VALUE**||
   returns the first index, within the target string, that does not belong
   to the number
   """
   i = 0 # index of the sequence
   sz = len(ch_seq)
   while i < sz :
      if (ch_seq[i] in arab_digits or
          ch_seq[i] == '.' or
          ch_seq[i] == ',') :
         i += 1
      else :
         break
   return i

def chk_latin_let(ch_seq) :
   """
   Retrieves the position of the first character that does not belong to a
   sequence of Latin letters.
   The input character sequence may contain leading characters that do not belong
   to the Latin alphabet. These characters will be skipped;
   ||**INPUT PARAMETER**||
   ch_seq -> the target string;
   ||**RETURN VALUE**||
   returns the sequence of Latin letters
   """
   i = 0 # index of the sequence
   sz = len(ch_seq)
   while i < sz :
      if (ch_seq[i] not in upper_Lat_letters and
          ch_seq[i] not in lower_Lat_letters) :
         i += 1
      else :
         break
   else :
      return ''
   start_idx = i
   while i < sz :
      if (ch_seq[i] in upper_Lat_letters or
          ch_seq[i] in lower_Lat_letters) :
         i += 1
      else :
         break
   return ch_seq[start_idx:i]

def str_to_int_noChk(ch_seq) :
   """
   Transforms a character sequence into an integer. No check is performed on the
   input sequence;
   ||**INPUT PARAMETER**||
   ch_seq -> the target string;
   ||**RETURN VALUE**||
   returns a two-element tuple:
           [0] a Boolean value that indicates whether the integer is either
               positive or negative;
           [1] the integer itself
   """
   if ch_seq[0] == '-' :
      is_negative = True
      value = int(ch_seq[1:])
   else :
      is_negative = False
      value = int(ch_seq)
   return is_negative, value

def str_to_int_chk(ch_seq) :
   """
   similar to str_to_int_noChk but, a check is performed on the elements of the sequence;
   ||**INPUT PARAMETER**||
   ch_seq -> the target string;
   ||**RETURN VALUE**||
   returns the converted value. If the sequence contains character that are not Arab digits
           (excluding the first character, which may be either the minus sign or the plus one),
           None will be returned
   """
   offset = 0 # set to one when the first character of the sequence is either a minus or a plus sign
   if (ch_seq[0] == '-' or
       ch_seq[0] == '+') :
      offset = 1
   target = ch_seq[offset:]
   if target.isdigit() :
      target = int(ch_seq)
   else :
      target = None
   return target
