Introduction
============

This package describes how to compile Meqtrees and related subproject. It is assumed you run Ubuntu, specifically 12.04.
It way work on other versions or distributions, but then you are on your own!

Preparations
============

MeqTrees and related packages depend on various 3rd party radio astronomy packages like
[[casacore|https://code.google.com/p/casacore/]]. If you want to can build these from source, but it can save you a lot
of time and effort by just using our pre-packaged binaries. Similarly to the binary package installation procedure, you
need to add the SKA-SA Launchpad PPA:
```shell
 $ sudo apt-get install -y software-properties-common python-software-properties
 $ sudo add-apt-repository ppa:ska-sa/main
 $ sudo apt-get update
```

now you can use `apt-get build-dep` to fetch the various build dependencies for hte packages:
```shell
 $ sudo apt-get build-dep -y kittens purr pyxis tigger meqtrees-timba meqtrees-cattery owlcat
```

More packages that are required for building and running the code:
```shell
 $ sudo apt-get install -y libcasacore-dev casacore-data python-astlib python-pyrap python-pip git build-essential make \
    python-matplotlib python-pyfits python-scipy python-qt4 python-qwt5-qt4 time
```


Obtaining the code
==================

First, decide where you want to build all the stuff. 

```shell
 $ export MEQTREES_BUILD=${HOME}/meqtrees-build
 $ mkdir ${MEQTREES_BUILD}
````

Then decide what you want to build. You have two options: the latest development tree, or a more stable release tarball. Old hands will be more familiar with the first option.

(Option 1, for old hands) Checkout latest git repository
------------------------------

```shell
 $ cd ${MEQTREES_BUILD}
 $ git clone https://github.com/ska-sa/kittens /build/kittens
 $ git clone https://github.com/ska-sa/purr /build/purr
 $ git clone https://github.com/ska-sa/pyxis /build/pyxis
 $ git clone https://github.com/ska-sa/tigger /build/tigger
 $ git clone https://github.com/ska-sa/meqtrees-timba /build/meqtrees-timba
 $ git clone https://github.com/ska-sa/meqtrees-cattery /build/meqtrees-cattery
 $ git clone https://github.com/ska-sa/owlcat /build/owlcat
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

and extract these with `tar zxvf` into `${MEQTREES_BUILD}`.




Building the software
=====================

Only meqtrees-timba requires compilation:

```shell
 $ mkdir ${MEQTREES_BUILD}/meqtrees-timba/build
 $ cd ${MEQTREES_BUILD}/meqtrees-timba/build && cmake .. && make -j
```


Using the software
==================

To use the software you need to OR install it OR adjust various python/library paths.

Installating the software
-------------------------

To install the software to your system run:
```shell
 $ cd ${MEQTREES_BUILD}/meqtrees-timba/build && && make install
 $ cd ${MEQTREES_BUILD}/kittens && python setup.py install
 $ cd ${MEQTREES_BUILD}/purr && python setup.py install
 $ cd ${MEQTREES_BUILD}/pyxis && python setup.py install
 $ cd ${MEQTREES_BUILD}/tigger && python setup.py install
 $ cd ${MEQTREES_BUILD}/meqtrees-cattery && python setup.py install
 $ cd ${MEQTREES_BUILD}/owlcat && python setup.py install
```

Running software from the build folder
--------------------------------------

```shell
 $ export M=${MEQTREES_BUILD}
 $ export PYTHONPATH=${PYTHONPATH}:${M}/kittens:${M}/purr:${M}/pyxis:${M}/tigger:${M}/meqtrees-cattery:${M}/owlcat:${M}/meqtrees-timba/PyApps
```