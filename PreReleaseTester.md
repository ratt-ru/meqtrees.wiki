

# Testing For The 1.1 Release

A pre-release, no warranty, run-at-own risk set of packages for [[MeqTrees|MeqTrees]] 1.1 is available here: 

[[http://www.oerc.ox.ac.uk/~meqtrees/repos/astro/pre-release/|http://www.oerc.ox.ac.uk/~meqtrees/repos/astro/pre-release/]] 

We're seeking pre-release testers. The following table lists the available platforms, and who's testing on them: 
[[!table header="no" class="mointable" data="""
 distro  |  32-bit || |  64-bit ||
         | testers | status | testers | status
 Fedora 11  |         |  +   |        |  + 
 OpenSUSE 11.1  |     |  +   |        |  + 
 Ubuntu 8.04  |       |  -   |        |  - 
 Ubuntu 8.10  |       |  +   |        |  + 
 Ubuntu 9.04  |       |  +   |        |    
 Ubuntu 9.10  |       |  +-  |        |  + 
"""]]

Issues: 

* 8.04: many fails because of qt-4.3. Some backwards compatibility is missing. 

* 9.10 32b: python-qwt5-qt4 package as shipped by Ubuntu is broken. 
