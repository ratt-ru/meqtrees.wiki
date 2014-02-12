#acl emanuelaorru:read,write,delete All:

= 3C147 Calibration Tutorial =

For starters, you will need to download a measurement set. If you have an working aips++ installation, use this MS:

* http://www.astron.nl/meqwiki-data/users/oms/3C147-Calibration-Tutorial/3C147_spw0.MS.tgz

People without aips++ can still do all of the calibration, except for running the autoflag tool. This tool is required to eliminate RFI; if you don't have aips++, use a "pre-flagged" MS instead, and skip the flagging steps of the tutorial:

* http://www.astron.nl/meqwiki-data/users/oms/3C147-Calibration-Tutorial/3C147_spw0_preflagged.MS.tgz

Also, download a sky model from here:

* http://www.astron.nl/meqwiki-data/users/oms/3C147-Calibration-Tutorial/3C147.MDL.
 
Then, start reading the [http://www.astron.nl/meqwiki-data/users/oms/3C147-Calibration-Tutorial/purrlog tutorial itself]. (Note that the tutorial was produced within a day by using PURR. You should learn to use PURR yourself as you calibrate!) 

Another Note: The above tutorial was produced with !MeqTrees release 1. With release 1.1 some screens have changed. This variant of the tutorial
[http://www.astron.nl/meqwiki-data/users/agw/3C147_preflagged_purrlog] uses the preflagged version of the 3C147 data set and shows
GUIs for the !MeqTrees 1.1 release. The original version of the tutorial has more detailed explanations of what's being done to the data but corresponding sections of this later tutorial should be looked at to check if data entry specifications have changed etc.

A different approach of correction for differential errors could be found in the following purrlog:

* http://www.astron.nl/meqwiki-data/users/eorru/purrlog_manu
