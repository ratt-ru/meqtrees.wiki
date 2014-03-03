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

**NB:** You need to be in the papino folder when you run vagrant up, vagrant gets the configuration from the Vagrantfile in the current folder.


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

Post-installation apt-get notes from Ian:
```
vagrant@precise64:~$ history | grep apt-get
    8  sudo apt-get install curl
   10  sudo apt-get install python-software-properties
   12  sudo apt-get python-meqtrees-cattery
   13  sudo apt-get update
   14  sudo apt-get python-meqtrees-cattery
   15  sudo apt-get install python-meqtrees-cattery
   30  sudo apt-get install lofar
   32  sudo apt-get install python-meqtrees-cattery
   36  sudo apt-get install python-meqtrees-cattery
```