# artemis

I wrote this program to act as a wrapper for command invocation. My aim with this project is to
provide an interface for presentation layers (like a GUI) intended for showing data provided
by the underlying hardware (CPU usage, RAM usage, process status etc...)

## Requirements

Python 3 is required to run the program. No external dependecy is necessary for invoking the script.
The REST API, on the other hand, needs the following packages:

- flask
- flask_cors
- uwsgi

I've included a requirement file that lists them

## Synopsis

First of all, the optional arguments have to prefixed by a double underscore rather than a double hyphen.
This peculiarity is necessary as the commands, that can be invoked, may use options themselves. Hence,
conflicts can arise whenever underscores are used.

> python3 artemis.py \<command\> \[\_\_command-options \<option-list\>\] \[\_\_use-shell\] \[\_\_executable-directory \<dir\>\]

| option | description |
| --- | --- |
| *command* | self-explanatory |
| *\_\_command-option* | a sequence of options supported by the to-be invoked command |
| *\_\_use-shell* | forces the use of the underlying shell rather than directly forking a new process |
| *\_\_executable-directory* | will be appended as the starting directory of the PATH environment variable |

currently, the following commands are supported:

- uptime (there is no need to use either the shell or modify _PATH_);
- restart_container.sh (see my *ydalir* repository).

## Additional resources

[REST API](docs/REST_API.md)
[Class diagram](docs/artemis_class_diagram.drawio)


