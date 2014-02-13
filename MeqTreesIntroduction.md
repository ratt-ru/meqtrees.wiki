

## Introduction

The matrix-based Measurement Equation (ME) of a Generic Radio telescope (see Hamaker, Bregman and Sault 1996 [[HBS_one.pdf|HBS_one.pdf]]) grew out of design studies for the  aips++ data reduction package. A complete list of fundamental references is given on the [[RadioAstronomyMeasurementEquations|RadioAstronomyMeasurementEquations]] page. A slide presentation giving a summary of the Measurement Equation and its relationship to the MeqTrees software package is given here ([[meqs_overview.pdf|meqs_overview.pdf]]). For those of you who suffer from insomnia, there is a multimedia audio/visual version of this presentation which is broken up into several parts. This part [[MeasurementEquation.mpeg|MeasurementEquation.mpeg]] describes the Measurement Equation and gives some historical context (see also the next section).  


## Radio Telescope Calibration History According to JEN

* Before 1980: 
      * rely on long-term stability 
      * use separate calibrator observations (before, during, after) 
Except for observations of strong 3C radio sources, the sensitivity of a typical synthesis telescope was limited by receiver noise, and most fields observed by e.g. the WSRT were noise-limited. The before and after method of calibration was entirely satisfactory for probably 80% of all observations. 

* 1980 - 2000: UV-plane, or scalar, selfcal 
      * solve for single complex parameter (antenna gain, phase) 
      * independent solution per integration period 
      * source model improvement by image calibration 
In the late 1970s the advent of more sensitive receivers and the longer baselines of the VLA prompted the advent of scalar self-calibration procedures. These methods derived a single complex gain factor for each telescope in an array. The single complex gain factor essentially describes all behaviour for a given antenna between the radio source and the correlator. Thse methods were very succesful; without them, the VLA would not have produced the many wonderful images for which it is famous.  

* 2000 ... Generalized, or matrix, selfcal 
      * matrix measurement equation 
      * solve for arbitrary subsets of parameters 
            * this includes source parameters 
      * handle image-plane effects (ionosphere, beamshapes, instrumental polarization, etc) 
Although standard self-calibration was very successful, as radio receiver sensitivity continued to improve it bacame clear that scalar self-calibration did not solve all imaging problems. For example gain factors could vary across a field of view, so that systemmatic residual errors would remain after the application of standard self calibration techniques. Generalized self-calibration allows for multiple independent gain factors along the path between a radio source and an antenna element.  


## The MeqTrees Software System

The ME formalism should be capable of describing the response of existing and future radio telescopes to incoming electromagnetic radiation. MeqTrees (or Measurement Equation Trees) is a very flexible toolkit which enables the user to implement the Measurement Equation in software. One can use MeqTrees to implement calibration schemes for existing telescopes or to simulate the behaviour of future radio telescopes. The second half of [[meqs_overview.pdf|meqs_overview.pdf]] gives an overview of the concepts underlying MeqTrees. This multimedia presentation (attachment:[[MeqTrees|Home]]_intro.mpeg) goes into more detail. 

Why another radio telescope data processing package? Firstly current packages may not adequately describe the ME for new telescopes such as LOFAR or the SKA. For example, some new telescopes such as LOFAR have time-variable primary beams, whereas existing synthesis instruments are mostly composed of parabolic antennas that track the sky with a constant beam. Secondly, current packages may be difficult to understand, modify or extend. 

The `Trees' part of the MeqTrees name comes from the fact that a mathematical expression can be described by means of a tree-like structure. 

Here is a mathematical expression  [[math_expression.png]] 

and here is the equivalent expression as a parsed mathematical tree. [[math_as_graph.png]] 

Basically the numerical values and the methematical operatiors connecting them are converted into what is called a directed acyclic graph. The ideas behind this approach are discussed in the first section `Parse Trees' of this paper [[PARSETREES.pdf|PARSETREES.pdf]] from which the two above diagrams are taken. 

If the graph displayed in the above diagram was run in MeqTrees, a request would start at the root of the tree (the + operator at the top) and filter down to the leaves (the nodes with no children below them)  

A Measurement Equation is just a mathematical expression, MeqTrees enables the user to create a ME specific to a particular situation or for a new instrument by combining together basic mathematical components (the MeqTree nodes). Howver MeqTrees nodes do more than just basic mathematics such as adding two values together; the nodes themselves usually do much of the fundamental `bookkeeping' about allowable data ranges such as time and frequency. Consequently the developer can (usually) concentrate on  algorithm concepts without having to worry about low-level bookkeeping details. 

We implement a MeqTrees script in an enhanced version of the python scripting language called Tree Description Language, which is usually shorted to TDL. In order for you to understand some of the more obscure constructs used in TDL, you really  need to read Oleg's TDL manual. This manual is available here: [[http://www.astron.nl/meqwiki/DocumentationProject?action=AttachFile&do=get&target=tdl-companion.pdf|http://www.astron.nl/meqwiki/DocumentationProject?action=AttachFile&do=get&target=tdl-companion.pdf]] 

An overview of the basic components of a TDL script is given on the [[ScriptOverview|ScriptOverview]] page. 

TDL scripts are normally loaded and run with the MeqBrowser. This provides a Graphical User Interface (GUI) to the system. It enables you to run and debug TDL scripts and visualize the contents of MeqTrees nodes. The [[MeqBrowserIntroduction|MeqBrowserIntroduction]] page shows you how to control the basic operations of the browser.   
