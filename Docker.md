Introduction
------------

Docker is a mix between chroot/jail and a Virtual Machine, without the overhead of a virtual machine. We prepared images containing the MeqTrees binary packages for you!


Installation
------------

Follow the instructions described here:

http://www.docker.io/gettingstarted/

Usage
-----

To download and run the trusted build image:
```shell
$ git clone https://github.com/ska-sa/papino
$ cd papino
$ sudo ./docker.sh
```

or check out the content of the `docker.sh` script. The script is quite basic. But first start reading the docker manual. The script is just an example on how to use docker, probably you want to use it in a different way.

If you don't want to `sudo` all the time you should add yourself to the **docker** group:

```shell
$ sudo addgroup `whoami` docker
```
Don't forget to relogin after adding yourself to the group. Members of the **docker** group can run Docker without special privileges.

Now you can point your browser to http://localhost:8888 to start
using an IPython environment.

Development or stable?
----------------------

Note that by default an image containing the latest stable meqtrees packages and related software is installed. If you want to build the bleeding edge from source, you should edit the `Dockerfile` - comment out the package install statement in uncomment `RUN /scripts/build.sh`.