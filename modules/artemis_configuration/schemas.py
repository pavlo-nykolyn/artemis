# Author: Pavlo Nykolyn
# Last modification date: 23/11/2025

"""
Defines JSON schemas that comes into play whenever JSON data received from
a client is to be validated
"""

api_schemas = {'invoke' : {
                           '$schema' : 'https://json-schema.org/draft/2020-12/schema',
                           'name' : 'Invoke schema',
                           'description' : 'describes the body of the invoke call',
                           'type' : 'object',
                           'properties' : {
                              'command-name' : {
                                 'name' : 'Executable name',
                                 'description' : 'either the name of a command or the name of a script',
                                 'type' : 'string'
                              },
                              'command-options' : {
                                 'name' : 'Option list',
                                 'description' : 'a sequence of options that are supported by the specified command',
                                 'type' : 'array',
                                 'items' : {
                                    'type' : 'string'
                                 }
                              },
                              'use-shell' : {
                                 'name' : 'Shell usage flag',
                                 'description' : 'forces the use of a native shell',
                                 'type' : 'boolean'
                              },
                              'executable-directory' : {
                                 'name' : 'Executable directory',
                                 'description' : 'contains the referenced executable',
                                 'type' : 'string'
                              },
                           },
                           'additionalProperties' : False,
                           'required' : ['command-name']
                          }
              }
