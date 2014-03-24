Introduction
============

Vagrant is a layer around virtual machine software (mostly VirtualBox) that manages virtual machine. It is actually really handy and can safe you a lot of time. In short you don't need to fool around with ISO images, follow the whole installation procedure etc. All that is replaced with a `Vagrantfile` that describes how to modify a prepared base (ubuntu) image into the desired shape. With that comes a handy command line tool that can be used to start, stop, recreate images and ssh into a running virtualbox. Really, it saves you a lot of time and effort. Only disadvantage is the memory/cpu overhead of running a virtual machine. A solution to that is [[Docker]].

Installation
============

OSX
---

 * Download and install VirtualBox from: https://www.virtualbox.org/
 * Download and install Vagrant from: http://www.vagrantup.com/

Ubuntu
------

```shell
$ sudo apt-get install virtualbox vagrant git
```

**note:** Ubuntu 12.04 ships with vagrant 1.0.1, which is too old to understand our config file - You need 1.1+. You can retrieve an up-to-date version from their [[download page|http://www.vagrantup.com/downloads]].

Get the Vagrantfile
===================

```shell
$ git clone https://github.com/ska-sa/papino
$ cd papino
```

Run the vagrant image
=====================

```shell
$ vagrant up
```

**NB:** This will take a while, but only the first time you run it.

**NB2:** You need to be in the papino folder when you run vagrant up, vagrant gets the configuration from the Vagrantfile in the current folder.


Using it
========

By default an Ipython interpreter is started on port 8888.
You can point your browser to http://localhost:8888 to start
using an IPython environment with a lot of astro python packages 
installed.

You can access the virtual machine with ssh:

````
 $ vagrant ssh
````

More
====

You can read more about it on the website:

http://docs.vagrantup.com/v2/getting-started/index.html

Other stuff
===========

For pybdsm & stuff, you need to install the `lofar` package:

```
vagrant@precise64:~$ sudo apt-get install lofar
```

If your MeqTrees can't find a Cattery, make a symlink in your home directory:

```
vagrant@precise64:~$ ln -s /usr/lib/python2.7/dist-packages/Cattery/
```

Development or stable?
======================

Note that by default an image containing the latest stable meqtrees packages and related software is installed. If you want to build the bleeding edge from source, you should edit the `provision.sh` file - comment out the package install statement and uncomment `/vagrant/scripts/build.sh`.

