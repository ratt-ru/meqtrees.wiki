Introduction
============

Vagrant is a layer around virtual machine software (mostly VirtualBox) that manages virtual machine. It helps you install virtual machines in an automated way, no manual ISO downloads are required. All that is replaced with a `Vagrantfile` that describes how to modify a prepared base (ubuntu) image into the desired shape. With that comes a command line tool that can be used to start, stop, recreate images and ssh into a running virtualbox. The only disadvantage is the memory/cpu overhead of running a virtual machine. A solution to that is [[Docker]].

Installation
============

You need to install VirtualBox and Vagrant first.

OSX
---

 * Download and install VirtualBox from: https://www.virtualbox.org/
 * Download and install Vagrant from: http://www.vagrantup.com/

Ubuntu
------

```shell
$ sudo apt-get install virtualbox vagrant git
```

**note:** Ubuntu 12.04 ships with vagrant 1.0.1, which is too old to understand our config file - You need 1.1+. You can retrieve an up-to-date version from their [[download page|http://www.vagrantup.com/downloads]]. Ubuntu 14.04 (trusty) comes with a more recent Vagrant.

Get the Vagrantfile
===================

Then you need to checkout the **papino** repository to get the Vagrant configuration.

```shell
$ git clone https://github.com/ska-sa/papino
$ cd papino
```

Run the vagrant image
=====================

To startup the virtual machine and configure (provision) it automatically run:

```shell
$ vagrant up
```

This will take a while, but only the first time you run it. It is important to note that you need to be in the papino folder when you run vagrant up, vagrant gets the configuration from the Vagrantfile in the current folder.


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

Now you are inside the virtual machine! You can run commands
as root using `sudo`, no password is required.

mapped folders
--------------

By default the `data` sub folder from the Papino git checkout
on the host system is mounted as `/data` in the virtual machine.
The root of the Papino checkout is mapped at `/vagrant`. All data
put here is shared between the host and the guest. 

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

Meqtrees - Development or stable?
=================================

Note that by default an image containing the latest stable meqtrees packages and related software is installed. If you want to build the bleeding edge from source, you should edit the `provision.sh` file - comment out the package install statement and uncomment `/vagrant/scripts/build.sh`.

