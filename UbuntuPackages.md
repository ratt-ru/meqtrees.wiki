To install the precompiled packages for Ubuntu 14.04 you need to add the [[Radio astronomy Launchpad PPA|https://launchpad.net/~radio-astro/+archive/main/]] to your system. This way you can easily *apt-get* the packages and updates will be automatically installed. If you want to know more about PPA's read about it [[here|https://help.launchpad.net/Packaging/PPA]].

**NOTE:** Don't try to install the packages on something else than Ubuntu 14.04. You will probably run intro troubles and we won't give you support.

To enable the radio-astro PPA run:

```shell
 sudo apt-get update
 sudo apt-get install -y python-software-properties software-properties-common
 sudo add-apt-repository -s ppa:radio-astro/main
 sudo apt-get update
```

Or if you don't mind running a downloaded script as root the one-liner:

```shell
 curl -s http://meqtrees.net/ubuntu.sh | sudo sh
```

Now to install MeqTrees (and other useful packages) run:
```shell
 sudo apt-get install meqtrees lwimager lofar
```
