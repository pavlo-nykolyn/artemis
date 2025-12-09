# Author: Pavlo Nykolyn
# version of the python interpreter
ARG image_version=
# slim images may be used
ARG use_slim
ARG token=${image_version:+:${image_version}}
ARG image_type=${use_slim:+-slim}
FROM python${token}${image_type}
# the time 
ENV TZ=Europe/Rome
COPY . /modules
# will be used by the uwsgi server
ARG bound_host=
ARG app_port=
# name of the file that defines the Flask application
ARG entrypoint_file=
# name of the Flask application
ARG callable=
ENV NUM_PROCESSES=1
ENV NUM_THREADS=1
ENV ORIGIN_HOST_SEQUENCE=
ENV ORIGIN_PORT=
EXPOSE ${app_port}/tcp
# installing a set of dependencies for the application
ARG proxy_socket=
WORKDIR /modules
# updating the time zone of the container
RUN ln --force --symbolic --no-dereference /usr/share/zoneinfo/${TZ} /etc/localtime && echo ${TZ} > /etc/timezone
# Python 3 packages
ARG requirement_file_name="requirements_api.txt"
RUN pip3 install ${proxy:+--proxy ${proxy_socket}} --requirement ${requirement_file_name}
# creating the .ini file for uwsgi
COPY <<CONTENT server.ini
[uwsgi]
   master=true
   http=${bound_host}:${app_port}
   wsgi-file=${entrypoint_file}
; name of the flask application that exposes the routes
   callable=${callable}
   processes=$(NUM_PROCESSES)
   threads=$(NUM_THREADS)
; appends a set of options to the input arguments of a python invocation
   pyargv=--origin-host-sequence $(ORIGIN_HOST_SEQUENCE) --origin-port $(ORIGIN_PORT)
CONTENT
# running the production server
ENTRYPOINT ["uwsgi", "--ini", "server.ini"]
