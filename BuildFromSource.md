Introduction
============

This package describes how to compile MeqTrees and related projects. It is assumed you run Ubuntu, specifically 18.04 - although this has been tested on 20.04 (without the GUI). It may work on other versions or distributions, but then you are on your own!

For those used to building MeqTrees from source on the old (svn-based, pre-2014) system, see [[these notes|BuildingFromSourceRoadmap13]].

Preparations
============

MeqTrees and related packages depend on various 3rd party radio astronomy packages like
[[casacore|https://github.com/casacore/casacore]]. You can get a list of package dependencies for the pipeliner components from the [[MeqTrees Timba|https://github.com/ska-sa/meqtrees-timba]] README. The distribution components needed to get the GUI to install are documented on the [[MeqTrees frontend|https://github.com/ska-sa/meqtrees-frontend]] README.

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
 $ git clone https://github.com/ska-sa/tigger-lsm 
 $ git clone https://github.com/ska-sa/meqtrees-timba 
 $ git clone https://github.com/ska-sa/meqtrees-cattery 
 $ git clone https://github.com/ska-sa/owlcat 
```
If you want GUI support (meqbrowser.py) you need to also checkout and include the
package in the install command
```shell
 $ git clone https://github.com/ska-sa/meqtrees-frontend
```

(Option 2, for newbies) Download stable tarball release
-------------------------------

Download the latest version of all subpackages from:
 * https://github.com/ska-sa/kittens/releases
 * https://github.com/ska-sa/purr/releases
 * https://github.com/ska-sa/pyxis/releases
 * https://github.com/ska-sa/tigger-lsm/releases
 * https://github.com/ska-sa/meqtrees-timba/releases
 * https://github.com/ska-sa/meqtrees-cattery/releases
 * https://github.com/ska-sa/owlcat/releases
 * https://github.com/ska-sa/meqtrees-frontend/releases

and extract these with `tar zxvf` into `$BUILD`.

Building the software
=====================
We will use virtual environments throughout although you may choose to install these by custom setting of PYTHONPATH.

We start by initializing a virtualenv. Note that since the GUI depends on packages that cannot be installed from PyPI (notably
the python3-qt4 and python3-sip packages) you need to augment the virtualenv initialization with ```--system-site-packages``` and
the installation with ```$BUILD/meqtrees-frontend```. If you need to develop on any of these python packages you can use the ```-e```
pip argument before the package that need to be called in place. 

The following will work with python3.8 as well, but if you do use that you may have to compile Qt4 and sip from source for your
distribution if the GUI is needed.
```shell
 $ virtualenv $BUILD/venvmt -p python3.6
 $ source $BUILD/venvmt/bin/activate
 $ pip install $BUILD/kittens $BUILD/purr $BUILD/pyxis $BUILD/tigger-lsm $BUILD/meqtrees-cattery $BUILD/owlcat
```

a. Enabling Timba development
-------------------------------

Only `meqtrees-timba` requires compilation. To develop Timba you will need to preferably build it in place as follows:

```shell
 $ cd $BUILD/meqtrees-timba
 $ mkdir build
 $ Tools/Build/bootstrap_cmake debug
 $ cd build/release 
 $ make -jN
```

where `N` is the number of cores you want to use for compilation.

and then including ```$BUILD/meqtrees-timba/install/symlinked-release/libexec/python``` to your PYTHONPATH and ```$BUILD/meqtrees-timba/install/symlinked-release/bin``` to PATH after activation of your virtualenv.

b. Installing Timba without development support
-----------------------------------------------

Here no additional modification of the PATH or PYTHONPATH is necessary. We will activate the virtualenv we created above and install into the
virtualenv bin, lib and shared folders.
```shell
 $ PYTHONVER=3.6 # or 3.8 if you initialized your venv with 3.8
 $ cd $BUILD/meqtrees-timba
 $ mkdir build
 $ cd build
 $ cmake  -DCMAKE_INSTALL_PREFIX=$BUILD/venvmt \
          -DCMAKE_BUILD_TYPE=Release \
          -DENABLE_PYTHON_3=ON \
          -DPYTHON_PACKAGES_DIR=/$BUILD/venvmt/lib/python${PYTHONVER}/site-packages
 $ make install -jN
```

where `N` is the number of cores you want to use for compilation.

After this operation is completed you should see the meqserver and pipeliner scripts available in the bin folder of your virtual environment. 

Note here that you can use a custom directory with Cattery scripts and tell MeqTrees to use this directory in place of the installed
Cattery by, for example, although this is generally not needed when the Cattery is installed in place as described above.
```shell
 $ export MEQTREES_CATTERY_PATH=<mycatterypath>/Cattery 
```

