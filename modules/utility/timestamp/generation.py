# Author: Pavlo Nykolyn
# Last modification date: 13/11/2025

"""
collects functions that generate time-stamp
data
"""

from datetime import datetime

# available formats
time_stamp_formats = ('%d-%m-%Y %H:%M:%S',
                      '%d-%m-%Y %H:%M:%S.%f',
                     )

def generate_current_ts(ts_format=time_stamp_formats[0],
                        timezone=None) :
   """
   generates the current time-stamp (the default behaviour is to
   use the local time reference)
   """
   dt = datetime.now(tz=timezone)
   return dt.strftime(ts_format)

def generate_current_difference(past,
                                aLogger) :
   """
   returns the difference, expressed in milliseconds, between the current
   time-stamp and a past one. The format of the latter is expected to be
   YYYY-MM-DD hh:mm:ss
   """
   difference = -1 # assuming that an exception will occur
   try :
      past_dt = datetime.strptime(past,
                                  '%Y-%m-%d %H:%M:%S')
   except ValueError :
      if aLogger :
         aLogger.append('the format of "{}" is not the expected one'.format(past),
                        Logger.prefixes['err'],
                        f_ts=True,
                        func_name=__func__.__name__,
                        module_name=__name__)
   else :
      difference = datetime.now() - past_dt
      difference = (difference.total_seconds()) * 1000
   return difference

def generate_milliseconds(hours,
                          minutes,
                          aLogger) :
   """
   Generates an amount of time, expressed in milliseconds, given:
   - a number of hours;
   - a number of minutes;
   """
   milliseconds = 0
   try :
      if hours :
         if hours < 0 :
            if aLogger :
               aLogger.append('hours cannot be represented by a negative value',
                              Logger.prefixes['err'],
                              f_ts=True,
                              func_name=__func__.__name__,
                              module_name=__name__)
         milliseconds = hours * 60 * 60 * 1000
      if minutes :
         if minutes < 0 :
            if aLogger :
               aLogger.append('minutes cannot be represented by a negative value',
                              Logger.prefixes['err'],
                              f_ts=True,
                              func_name=__func__.__name__,
                              module_name=__name__)
         milliseconds += minutes * 60 * 1000
   except TypeError :
      if aLogger :
         aLogger.append('either {} or {} is not a number'.format(hours,
                                                                 minutes),
                        Logger.prefixes['err'],
                        f_ts=True,
                        func_name=__func__.__name__,
                        module_name=__name__)
   return milliseconds
