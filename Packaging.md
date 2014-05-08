How to make a new release
=========================

tarball
-------
 * Clean up the source tree, make sure it is compiling etc.

 * Go to https://github.com/ska-sa/PACKAGE/releases/new and make new release.
   Give it a proper tag name, like v1.3.0

PGP key and launchpad
---------------------

Set up a php key for signing the packages and uploading to launchpad. You only need to do this once.

Follow these steps:
 * http://packaging.ubuntu.com/html/getting-set-up.html#create-your-gpg-key
 * http://packaging.ubuntu.com/html/getting-set-up.html#get-a-launchpad-account
 * http://packaging.ubuntu.com/html/getting-set-up.html#upload-your-gpg-key-to-launchpad
 * http://packaging.ubuntu.com/html/getting-set-up.html#configure-your-shell

making the package
------------------

to build and upload a package:

 * install requirements (optional):

```shell
   $ sudo apt-get install git devscripts dput
```

 * download the tarball, which is named TAG.tar.gz, e.g. v1.3.3.tar.gz

 * rename the tarball to PACKAGE_VERSION.orig.tar.gz e.g. meqtrees-cattery_1.3.3.orig.tar.gz

 * extract the tarball (subdirectory will be named PACKAGE-VERSION)

 * get the debian package files:

```shell 
   $ cd PACKAGE-VERSION
   $ git clone git@github.com:ska-sa/PACKAGE-debian debian  # PACKAGE is e.g. meqtrees-cattery
```

 * make sure you are in the right branch. Idea is that every Ubuntu/Debian
   release has it own branch in the repo. At the moment only precise (12.04) is supported

```shell
   $ cd debian
   $ git branch
   * precise
```

 * increase the debian version number:

```shell
   $ cd .. # now back in the PACKAGE-VERSION folder
   $ dch 
```

   You can also manually update debian/changelog. Make sure the
   email address is your valid PPA maintainer address and if the Ubuntu release
   is correct. Version number should be
   \<version\>-\<packageversion\>\<ubunturelease\>\<packageversion\>
   for example ```1.3.0-1precise1``` (NB: packageversion is always "1" for now). 

   I.e. each new source release starts at "x.y.z-1precise1", then goes to "x.y.z-2precise1" if a new 
   debian package is released. (NB: we add the ubuntu release specific version to the package version,
   otherwise launchpad won't accept the package. You can't upload the
   same package version combination for multiple releases.)

   Typical changelog message is "new upstream release".
   
 * check if the package is building:

```shell
   $ dpkg-buildpackage
```

 * fix problems -- patches under ./debian may need fiddling with if the upstream package has changed considerably. Running ```dpkg-source --commit``` will generate new patch files under ./debian based on
any changes made to the source tree.

 * commit changes to PACKAGE-debian to the repository (as a minimum, this is the new version number).
Might need to ```git add``` any new patch files generated at the previous step:

```shell
   $ pushd debian && git commit -a && git push && popd
```
   Typical commit message is "new upstream release".

 * make a signed source package: 

```shell
   $ debuild -S -sa
```

 * upload the package:

```shell
   $ dput ppa:ska-sa/main ../PACKAGE_VERSION_source.changes
```

If all goes well you'll receive an email from launchpad that the new package has been accepted. Then, go to  https://launchpad.net/~ska-sa/+archive/main/+packages to check the package build status.