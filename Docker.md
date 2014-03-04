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
$ sudo ./rundocker.sh
```

or check out the content. The script is quite basic.


Alternatively you can build your own image:
```shell
$ sudo ./builddocker.sh
```

If you don't want to `sudo` all the time you should add yourself to the **docker** group:

```shell
$ sudo addgroup `whoami` docker
```
Don't forget to relogin after adding yourself to the group. Members of the **docker** group can run Docker without special privileges.

Now you can point your browser to http://localhost:8888 to start
using an IPython environment.