## page was renamed from PreliminaryCoursePlan
= Prerequisites =
 * everyone has a working system and access to test data and test scripts.

 * Documentation:

  * updated list of nodes
  * TDL

= Monday =
morning - 15:00

 * running the system: browser, meqserver, etc.

 * toy TDL scripts: structure, editing, correcting

 * running scripts, requests, results, visualization

 * the concept of bookmarks

 * exercising with toy scripts

15:00 - evening

 * working with MSs

 * simple Sink-only and Spigot2Sink trees

 * possibly resampling?

Need to produce: templates and toy scripts, sample MS


= Tuesday =

 * ME for a single polarized point source

 * predict tree for single point source (based on 343 tree)

 * more on MSs, I/O records, how MS header gets mapped to a tree

 * running predict tree, inspecting uv data, imaging (running external stuff from TDL)

 * TDLOptions in the browser

 * applying a simple G Jones corruption

 * exercises: creating your own G jones, adding a spectral index

Need to produce: suitable MS, reworked 343 script

= Wednesday =
 * a short taste of the solver

 * the full-sky ME:

  * summing over sources
  * image-plane effects
 * OMS framework

 * tree with N point sources

 * tree with N point sources and individual beam gains (i.e. CLAR or something)

 * exercises: producing other image-plane effects

Need to produce: block diagram of framework

= Thursday =
 * full ME using multiple source representations

  * point sources 
  * gaussians and shapelets (i.e. analytics)
  * images and UVBricks
 * a predict tree with a mix of sources

 * more image-plane effects

 * using the Compounder and expressions
 * differential trees (one predict minus another)

 * exercises: play with differential trees, implement your own expressions

= Friday =
 * the LSM

 * a multiple-source predict tree using an LSM, illustrating swapping in of different LSMs.
 
 * more on expressions

 * preview of Advanced Topics:

  * calibration (solving)
  * flagging
  * advanced visualization
  * parameter management
 * subversion, bugzilla, rebuilding the system

 * inarg GUI
