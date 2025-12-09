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

## How to deploy the server as a Docker container

the provided Dockerfile enables a certain degree of flexibility for both image and container
configuration. In particular, images can be configured through the following variables:

| variable | description |
| --- | --- |
| *image\_version* | version of the base Python image |
| *use\_slim* | if defined, a slim base image will be used during the build procedure |
| *app\_port* | service port of the WSGI application |
| *entrypoint\_file* | the file defining the WSGI application |
| *callable* | the WSGI application |
| *proxy\_socket* | socket address of a proxy server used during the installation of Python packages |
| *requirement\_file\_name* | name of the requirements file used by pip |
| *NUM\_PROCESSES* | number of processes spawned by uwsgi for the application |
| *NUM\_THREADS* | number of threads spawned by uwsgi for the application |
| *ORIGIN\_HOST\_SEQUENCE* | the sequence of hosts (identified through either an IP address or a domain name) authorized to generate a CORS request |
| *ORIGIN\_PORT* | service that generates a CORS request (the default one is 80) |

the last four variables are also environment variables and their values may be initialized/overridden during container initialization.

A sample build command (I use BuildKit) is the following one:

```bash
docker buildx build --file 'Dockerfile' --build-arg 'app_port=9600' --build-arg 'entrypoint_file=artemis_api.py' --build-arg 'callable=puppeteer' --output 'type=image,name=puppeteer_server,push=false' .
```

once an image is available, the following run command can be used to create a container. Remember to set a host interface within the publish
option to limit access to the container:

```bash
docker run --detach --name 'puppeteer_server' --volume '/var/run/docker.sock:/var/run/docker.sock' --volume '/bin/docker:/bin/docker' --publish '9600:9600' puppeteer_server
```

(the bind mounts are necessary only for the *restart\_container.sh* script)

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
| --- | --- |
| duration | the up-time of the system expressed in milliseconds (only for the --pretty and --since options) |
| logged-in-users | how many users are logged-in at call-time |
| averages | a JSON object made of three keys. Each one expresses a load average for the last given amount of minutes |

#### free

| key | value |
| --- | --- |
| ram | Dynamic memory indications encoded as a JSON object made by six keys at the most. Each key references an amount of bytes |
| swap | same as ram but, related to swap memory. The JSON object references no more than three keys |

## /puppeteer/check

if the call returns this JSON object:

```
{"api-code" : 0}
```

then the service can be considered available
