Introduction
============

This package describes how to compile MeqTrees and related projects. It is assumed you run Ubuntu, specifically 12.04. It may work on other versions or distributions, but then you are on your own!

For those used to building MeqTrees from source on the old (svn-based, pre-2014) system, see [[these notes|BuildingFromSourceRoadmap13]].

Preparations
============

MeqTrees and related packages depend on various 3rd party radio astronomy packages like
[[casacore|https://code.google.com/p/casacore/]]. If you're masochistically inclined, you can build these from source, but it can save you a lot
of time and effort by just using our pre-packaged binaries. Similarly to the binary package installation procedure, you
need to add the SKA-SA Launchpad PPA:
```shell
 $ sudo apt-get install -y software-properties-common python-software-properties
 $ sudo add-apt-repository -s ppa:radio-astro/main
 $ sudo apt-get update
```

now you can use `apt-get build-dep` to fetch the various build dependencies for the MeqTrees-related packages:
```shell
 $ sudo apt-get build-dep -y kittens purr pyxis tigger meqtrees-timba meqtrees-cattery owlcat
```

More packages that are required for building and running the code:
```shell
 $ sudo apt-get install -y libcasacore2-dev casacore-data python-astlib python-casacore python-pip git build-essential make \
    python-matplotlib python-pyfits python-scipy python-qt4 python-qwt5-qt4 time
```


Obtaining the code
==================

First, decide where you want to keep all the MeqTrees-related source stuff. It could be `$HOME/meqtrees`, it could just be `$HOME`, etc. We'll refer to this directory as `$BUILD` from now on.

Then decide from what sources you want to build. You have two options: the latest development tree straight from the git repository (useful if want to update to the bleeding edge often), or a more stable release tarball. Old hands will be more familiar with the first option.

(Option 1, for old hands) Checkout latest git repositories
------------------------------

```shell
 $ cd $BUILD
 $ git clone https://github.com/ska-sa/kittens 
 $ git clone https://github.com/ska-sa/purr 
 $ git clone https://github.com/ska-sa/pyxis 
 $ git clone https://github.com/ska-sa/tigger 
 $ git clone https://github.com/ska-sa/meqtrees-timba 
 $ git clone https://github.com/ska-sa/meqtrees-cattery 
 $ git clone https://github.com/ska-sa/owlcat 
```

(Option 2, for newbies) Download stable tarball release
-------------------------------

Download the latest version of all subpackages from:
 * https://github.com/ska-sa/kittens/releases
 * https://github.com/ska-sa/purr/releases
 * https://github.com/ska-sa/pyxis/releases
 * https://github.com/ska-sa/tigger/releases
 * https://github.com/ska-sa/meqtrees-timba/releases
 * https://github.com/ska-sa/meqtrees-cattery/releases
 * https://github.com/ska-sa/owlcat/releases

and extract these with `tar zxvf` into `$BUILD`.

Building the software
=====================

Only `meqtrees-timba` requires compilation:

```shell
 $ cd $BUILD/meqtrees-timba
 $ mkdir build
 $ Tools/Build/bootstrap_cmake release
 $ cd build/release 
 $ make -jN
```

where `N` is the number of cores you want to use for compilation.


Running the software
==================

To run the software, again you have two option. Option 1 (old hands, more suitable if you track the repository version) is to adjust your PATH, PYTHONPATH, etc. settings to run MeqTrees "live" from your `$BUILD` directory. This requires no installation. Option 2 (newbies) is to install the software "properly" -- go for this if you don't really plan to update often (or at all).
.
Option 1: Running "live" from the build folder
--------------------------------------

You will probably want to add this to your `.bashrc`:

```shell
 $ export MQT=$BUILD   # or whatever your build directory is, perhaps $HOME
 $ export PATH=$MQT/tigger/Tigger/bin:$MQT/purr/Purr/bin:$MQT/owlcat/Owlcat/bin:$MQT/pyxis/Pyxis/bin:$PATH
 $ export PYTHONPATH=$MQT/owlcat:$MQT/pyxis:$MQT/kittens:$MQT/purr:$MQT/tigger:$PYTHONPATH
 $ export TIMBA_PATH=$MQT/meqtrees-timba
 $ source $MQT/meqtrees-timba/install/timba-init.sh
 $ timba-setup release
```

Furthermore, you need to make sure MeqTrees loads your "live" version of the Cattery. Either explicitly set 

```shell
 $ export MEQTREES_CATTERY_PATH=$BUILD/meqtrees-cattery/Cattery 
```

or make a symlink to it in your home directory:

```shell
 $ cd ~ 
 $ ln -s $BUILD/meqtrees-cattery/Cattery 
```

Run the meqbrowser and check Help|About to make sure it's picking up the Cattery you expect.


Option 2: Properly installing the software
-------------------------

To install the software to your system run:
```shell
 $ cd ${BUILD}/meqtrees-timba/build/release && && make install
 $ cd ${BUILD}/kittens && python setup.py install
 $ cd ${BUILD}/purr && python setup.py install
 $ cd ${BUILD}/pyxis && python setup.py install
 $ cd ${BUILD}/tigger && python setup.py install
 $ cd ${BUILD}/meqtrees-cattery && python setup.py install
 $ cd ${BUILD}/owlcat && python setup.py install
```

