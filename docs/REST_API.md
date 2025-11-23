# artemis REST API

the REST API, currently, exposes the following calls:

| call | method | description |
| --- | --- | --- |
| */puppeteer/invoke* | POST | invokes a command and returns an appropriate JSON object |
| */puppeteer/check* | GET | checks the availability of the service |

## How to launch a uwsgi server

a sample .ini configuration file would be the following one:

```
[uwsgi]
   master=true
   http=:9600
   wsgi-file=artemis_api.py
; name of the flask application that exposes the routes
   callable=puppeteer
   processes=1
   threads=1
```

the caller shall use the following command to run the production server:

> uwsgi --ini \<configuration-file\>

## /puppeteer/invoke

the JSON object that shall be used within the body can define the following key/value pairs :

| key | description |
| --- | --- |
| command-name | the name of the command that is to be invoked |
| command-options | a sequence of options supported by the given command |
| use-shell | forces the use of an underlying shell rather than creating a child process directly |
| executable-directory | will become part of the PATH environment variable |

the *modules/artemis_configuration/schemas.py* file contains the JSON schema definition for the call.

### Response body

the content of the returned object depends on the invoked command, its options and whether or not the
invocation did succeed. Possible combinations are:

**unsuccessful input validation**

| key | value |
| --- | --- |
| api-code | 1 (input error) |
| api-message | indicates what went wrong during the validation process |

**unsuccessful command execution**

| key | value |
| --- | --- |
| api-code | 2 (command error) |
| command-code | a value from the *errno* set |

**unsuccessful command response parsing**

| key | value |
| --- | --- |
| api-code | 3 (another error) |
| error | error message |

**successful response parsing**

#### uptime

| key | value |
| duration | the up-time of the system expressed in milliseconds (only for the --pretty and --since options) |
| logged-in-users | how many users are logged-in at call-time |
| averages | a JSON object made of three keys. Each one expresses a load average for the last given amount of minutes |

## /puppeteer/check

if the call returns this JSON object:

```
{"api-code" : 0}
```

then the service can be considered available
