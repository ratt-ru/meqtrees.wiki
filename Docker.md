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
$ ./rundocker.sh
```

or check out the content. The script is quite basic.


Alternatively you can build your own image:
```shell
$ ./builddocker.sh
```

Now you can point your browser to http://localhost:8888 to start
using an IPython environment.