
This page aims to list some past and ongoing MeqTree success stories, and also provides a jumping-off point for individual project pages. If you're a project contributor, then please update this page as you see fit. If you're just casually browsing, then please forgive our contributors if they haven't filled in their section yet. 


# Calibrating direction-dependent effects in JVLA data

The equatorial [[[https://science.nrao.edu/facilities/evla|https://science.nrao.edu/facilities/evla]] JVLA] observations shown below were blighted by the fact that the 0.6 Jy phase calibrator was situated close to the first null of the primary beam to the south of the target field. The traditional approach of interpolating the gain solutions derived from the phase calibrator onto the target field did not yield a useful map as the visibility corruptions in the target field observations were dominated by the direction-dependent beam gains rather than the usual instrumental drifts. Panel (a) below shows a map formed from one of the scheduling blocks _after deconvolution_ was attempted. Application of the [[[http://adsabs.harvard.edu/abs/2011A%26A...527A.107S|http://adsabs.harvard.edu/abs/2011A%26A...527A.107S]] differential gains] algorithm in [[MeqTrees|MeqTrees]] allowed this source to be modelled and subtracted resulting in map (b). Automating this procedure and applying it to all of the data results in the thermal noise limited map shown in panel (c). Full details can be found [[[http://arxiv.org/abs/1209.4660|http://arxiv.org/abs/1209.4660]] in this paper], including a [[MeqTrees|MeqTrees]] simulation which reproduces the effect. 

attachment:WHDF_EVLA_X_band.jpg 


# SKADS Simulations

[[MeqTrees|MeqTrees]] has been and is being extensively used as a simulation tool as part of the [[[http://www.skads-eu.org|http://www.skads-eu.org]] SKADS] [[[http://www-astro.physics.ox.ac.uk/~ianh/end2end/|http://www-astro.physics.ox.ac.uk/~ianh/end2end/]] simulations programme], interfacing directly with the [[[http://s-cubed.physics.ox.ac.uk|http://s-cubed.physics.ox.ac.uk]] SKADS simulated skies]. A PDF showing an overview of these on-going efforts can be found[attachment:DS2-Malta_Heywood_20090109.pdf here], as presented at the January SKADS meeting in Malta. 


# LOFAR CS1 Calibration

[[MeqTrees|MeqTrees]] and CASA/AIPS++ were used to produce the initial high quality images from LOFAR data. The lessons learned in calibrating LOFAR CS1 data enabled us to test the full system and will also guide the development of calibration algorithms for the full LOFAR. There are too many presentations/talks/articles about these results so just  [[[http://www.google.com/search?hl=en&q=sarod+lofar&start=30&sa=N|http://www.google.com/search?hl=en&q=sarod+lofar&start=30&sa=N]] search the web]. There is also a [attachment:lofar_calibration_tutorial.pdf tutorial ] on this. 


# WSRT Calibration: Dealing With Off-axis Effects

This project was aimed at demonstrating the advantages of ME-based calibration, by using [[MeqTrees|MeqTrees]] to calibrate a WSRT observation to a level better than NEWSTAR. The project successfully showed that subtle off-axis effects, which NEWSTAR (or peeling) is unable to deal with, can be taken care of by solving for differential gains. 

A summary of the results was presented at the "Imaging and Calibration Algorithms for EVLA, e-MERLIN and ALMA" workshop ([[[http://astrowiki.physics.ox.ac.uk/cgi-bin/twiki/view/Algorithms2008/WebHome|http://astrowiki.physics.ox.ac.uk/cgi-bin/twiki/view/Algorithms2008/WebHome]] Oxford, Dec 2008]), at the first LOFAR Data Processing School ([[[http://usg.lofar.org/workshop/|http://usg.lofar.org/workshop/]] Dwingeloo, Feb 2008]), and at an ASTRON Astrolunch (Dec 2008). Here's a PDF of the [attachment:beat_newstar.pdf presentation.] 

Detailed logs of the project may be found here: [[OlegSmirnov/CalibrationEfforts|OlegSmirnov/CalibrationEfforts]]. 


# Focal Plane Array Simulations

Tony Willis has been using MeqTrees for studies of focal plane array beamforming techinques. Here is his [attachment:agw_calim09.pdf presentation] given at the recent CALIM 09 workshop in Socorro NM in April 09. These figures, taken from slides 16 and 17 of the presentation, show the difference in off-boresight phased array beams as a function of beamformer weighting procedures.  

attachment:Conjugate.png attachment:Gaussian.png 


# Generic EJones Project

The 2x2 EJones matrix models the shape of the primary beam of a radio-astronomical station, i.e. a dish, with or without a focal-plane array, or a phased array. Virtually none of the existing radiotelescopes uses an accurate model, thus severely limiting the wide-field dynamic range that they can achieve. The new telescopes will be much more sensitive, and much more ambitious in terms of dynamic range, over wide fields, a broad frequency range and in full polarization. A good EJones model, separately for each individual station in the array, will be indispensable for them. 

[[MeqTrees|MeqTrees]] is ideally suited for the development of EJones models for a wide range of station types, and for finding the most effective way to use them for calibration (and simulation). For more information, see [[GenericEjonesProject|GenericEjonesProject]].   


# Floptix
