# Author: Pavlo Nykolyn
# Last modification date: 23/11/2025

"""
Provides a REST API for the artemis program
"""

import argparse
from flask import Flask, request, jsonify
from flask_cors import CORS
from jsonschema import validate
from jsonschema.exceptions import ValidationError
from artemis_configuration.schemas import api_schemas
from process_management.initializer import Initializer
from process_management.parsing.response_parser import Response_parser
from utility.generic.tcp_ip_utils import chk_port
from utility.logging.logger import Logger

aParser = argparse.ArgumentParser(description='''Exposes a REST API that acts as a wrapper for command invocation''')

arg_coll = ({'namespace_ID' : 'origin_host_sequence',
             'CLI_ID' : '--origin-host-sequence',
             'help_str' : 'A set of hosts that is able to generate requests. Each one can be identified either by an IP address or a domain name'},
            {'namespace_ID' : 'origin_port',
             'CLI_ID' : '--origin-port',
             'help_str' : 'the port that services CORS requests'})

aParser.add_argument(arg_coll[0]['CLI_ID'],
                     action='store',
                     nargs='*',
                     default=[],
                     dest=arg_coll[0]['namespace_ID'],
                     help=arg_coll[0]['help_str'])
aParser.add_argument(arg_coll[1]['CLI_ID'],
                     action='store',
                     nargs='*',
                     default=None,
                     dest=arg_coll[1]['namespace_ID'],
                     help=arg_coll[1]['help_str'])

in_coll = aParser.parse_args()
d_in_coll = vars(in_coll)

aLogger = Logger()

host_sequence = d_in_coll[arg_coll[0]['namespace_ID']]
# creating the authority component(s)
authority_sequence = []
if not len(host_sequence) :
   authority_sequence.append('*')
else :
   for host in host_sequence :
      authority_sequence.append('http://' + host)

origin_port = d_in_coll[arg_coll[1]['namespace_ID']]
# the origin port will be used only if at least a single host has been specified
if (len(host_sequence) and
    origin_port) :
   # checking the value used to configure the origin port
   if len(origin_port) > 1 :
      aLogger.append('{} holds multiple values. A single origin port shall be specified'.format(origin_port),
                     Logger.prefixes['err'],
                     f_ts=True,
                     module_name=__name__)
      exit()
   origin_port = origin_port[0]
   f_check, port_type = chk_port(origin_port)
   if not f_check :
      aLogger.append('{} is not a valid TCP port'.format(origin_port),
                     Logger.prefixes['err'],
                     f_ts=True,
                     module_name=__name__)
      exit()
   else :
      aLogger.append('Origin port: {}/TCP -> {}'.format(origin_port,
                                                        port_type),
                     Logger.prefixes['err'],
                     f_ts=True,
                     module_name=__name__)
   # updating the authority sequence with the origin port
   idx_sequence = range(authority_sequence)
   for idx in idx_sequence :
      authority_sequence[idx] += ':' + origin_port

puppeteer = Flask(__name__)

puppeteer.json_provider_class.ensure_ascii = True
puppeteer.json_provider_class.compact = True

CORS(
    puppeteer,
    resources=r'/puppeteer/*',
    origins=authority_sequence,
    methods=['GET', 'POST', 'OPTIONS'],
    allow_headers=['Content-Type'],
    max_age=3600
)

# a set of error codes that may be launched by an API call
artemis_api_codes = {'no-error' : 0,
                     'input-error' : 1,
                     'command-error' : 2,
                     'another-error' : 3
                    }

# requires a JSON object that defines the following fields:
# - command -> string;
# - option -> JSON array (each element is expected to be a string);
@puppeteer.route('/puppeteer/invoke', methods=['POST'])
def invoke_command() :
   processed_data = {}
   try :
      validate(request.get_json(),
               schema=api_schemas['invoke'])
      validated_cluster = request.get_json()
   except ValidationError as veInstance :
      processed_data['api-code'] = artemis_api_codes['input-error']
      processed_data['api-message'] = veInstance.message
   else :
      # invoking the command
      aParser = Response_parser(validated_cluster['command-name'],
                                aLogger=aLogger)
      aParser.update_options(validated_cluster['command-options'])
      anInitializer = Initializer(aParser,
                                  use_shell=validated_cluster['use-shell'],
                                  executable_dir=validated_cluster['executable-directory'],
                                  aLogger=aLogger)
      answer, return_code = anInitializer.invoke()
      if return_code == 0 :
         processed_data = aParser.parse(answer)
         if 'error' in processed_data :
            # the command got through successfully but, the parser could not just make it ...
            processed_data['api-code'] = artemis_api_codes['another-error']
      else :
         processed_data['api-code'] = artemis_api_codes['command-error']
         processed_data['command-code'] = return_code
   return processed_data

# performs a simple service availability check
@puppeteer.route('/puppeteer/check', methods=['GET'])
def check_availability() :
   return {'api-code' : artemis_api_codes['no-error']}
