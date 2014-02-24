To install the precompiled packages on Ubuntu 12.04 you need to add the [[SKA-SA Launchpad PPA|https://launchpad.net/~ska-sa/+archive/main/]] to your system. This way you can easily *apt-get* the packages and updates will be automatically installed. If you want to know more about PPA's read about it [[here|https://help.launchpad.net/Packaging/PPA]].

To enable the SKA-SA PPA run:

```shell
 $ sudo apt-get update
 $ sudo apt-get install -y python-software-properties
 $ sudo add-apt-repository ppa:ska-sa/main
 $ sudo apt-get update
```

Or if you don't mind running a downloaded script as root the one-liner:

```shell
 $ curl -s https://github.com/ska-sa/meqtrees/raw/master/ubuntu.sh | sudo sh
```

Now to install MeqTrees run:
```shell
 $ sudo apt-get install python-meqtrees-cattery
```

The repository contains much more radio astronomy packages which you can use:
 * python-meqtrees-cattery
 * python-meqtrees-timba
 * pyxis
 * libwcs4
 * wcslib-dev
 * wcslib-doc
 * wcslib-tools
 * libcasacore-dev
 * casacore
 * casacore-data
 * libcasacore1
 * kittens
 * purr
 * python-astlib
 * python-purr
 * python-tigger
 * python-pyrap
 * python-owlcat
 * python-kittens
 * lwimager
 * python-pyxis
 * rpfits
 * lofar
