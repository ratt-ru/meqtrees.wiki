
# Tigger
[[tigger_logo.png]]  |  Tigger is a FITS viewer and sky model management tool developed as part of MeqTrees, but also available separately. Tigger is written entirely in Python, and features a modern Qt-based GUI for displaying FITS images and overlaying "sky models" (i.e. catalogs). Tigger was initially conceived as a sky model manager, but it was quickly realized that it would be awfully nice if these models could be plotted on top of sky images, so a FITS viewer was introduced and functionality quickly snowballed. A [[Tigger User's Guide|https://storage.googleapis.com/meqtrees/Public/TiggerUsersGuide.purrlog/index.html]] is now available.



## Tigger as a FITS viewer

Tigger is heavily influenced by the wonderfully feature-rich [[Karma/kvis|http://www.atnf.csiro.au/computing/software/karma/]] viewer of Richard Gooch, but also borrows ideas from [[SAO DS9|http://hea-www.harvard.edu/RD/ds9/]] package, trying to combine these with a modern and (hopefully) less frustrating GUI. 

The screenshot below shows off the colourmap control dialog, with (kvis-influenced) histogram-based controls for changing the colour levels, etc. The image display shows the use of a mouse-based "image ruler", and a live mouse position tracker at the bottom of the window. 

[[tigger_screen1.png]] 

Tigger uses wcslib to map pixel to world coordinates. One upshot of this is that multiple images (with, potentially, different resolutions and centre coordinates) can be correctly shown (and blink-compared) in the same plot. You can see this in the screenshot below. This also shows off the live zoom & cross-section tools: 

[[tigger_screen2.png]] 

There's support for quick on-the-fly image mathematics (see below). Since Python itself is used to parse the expression, rather complicated things may be computed: 

[[tigger_screen3.png]] 


## Tigger as a sky model manager

Where Tigger really shines is as a sky model manager. A sky model is essentially a source catalog with some extra bells and whistles. Some of the more powerful features here are fairly specific to radio astronomy and to processing in MeqTrees. More generally, Tigger can be used to visualize arbitrary source catalogs (specified as ASCII files), and to superimpose these onto FITS images.  

[[tigger_screen4.png]] 


## Installing Tigger

Tigger distributions are available via the KERN suite (http://kernsuite.info/) and PIP (``pip install tigger``).

If your system supports neither, you can try your luck installing it by hand. Tigger is pure Python, so your only problem is getting the dependency packages together. Start by git cloning the following two repositories:

https://github.com/ska-sa/tigger
https://github.com/ska-sa/tigger-lsm

...and add the two resulting directories to your ``PYTHONPATH``. The ``tigger`` executable lives under ``tigger/TigGUI/bin``. Then, check the ``setup.py`` files for required dependencies.

