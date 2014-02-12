

# MeqTree Dependency Issues


## Action items
[[!table header="no" class="mointable" data="""
 Dependency  |  From  |  Action  |  Who  |  When 
 numpy  |  server  |  keep core dependency  |   |  
 pgplot  |  casacore  |  keep core dependency (needed for linking only, not actually used)  |   |  
 fftw3  |  server  |  keep core dependency  |   |  
 wcslib  |  server  |  keep core dependency  |   |  
 cfitsio  |  server  |  keep core dependency  |   |  
 blitz++  |  server  |  keep core dependency  |   |  
 python-pyfits  |  purr/cal/sim  |  keep core dependency  |   |  
 python-imaging  |  purr  |  keep core dependency  |   |  
 lapack, blas  |  casacore  |  keep core dependency (needed for linking only, not actually used)  |   |  
 qwt5, python-qwt5  |  GUI  |  keep but investigate alternatives (VTK?)  |  Tony  |  1.1 
 qt4, python-qt4  |  GUI  |  keep core dependency  |   |  
 python-pychart  |  purr  |  add core dependency  |  Chris, Oleg  |  1.1 
 qscintilla2, python-qscintilla2  |  GUI  |  finish port, keep core dependency  |  Oleg  |  1.1 
 vtk, python-vtk  |  GUI  |  remove import warnings, ship if practical  |  Tony,Chris  |  1.1 
 ds9  |  optional  |  keep shipping  |   |  
 casacore  |  server  |  lobby for official support  |  Jan  |  1.1 
 casarest  |  cal/sim 
 pyrap  |  cal/sim  
 aips++  |  cal   |  move flagging to casarest  |  Oleg  |  none 
 cmake  |  build  |  only needed on build systems  |   |  
 python-numarray  |  none  |  remove, see what breaks, fix it  |  Chris  |  1.1 
 python-matplotlib  |  none  |  terminate with prejudice  |  Oleg  |  yesterday 
 karma  |   |  remove from documentation (or at least make it clear that it's not part of system)  |  Oleg  |  1.1 
"""]]
