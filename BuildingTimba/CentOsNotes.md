
With help from Thomas Bennett (tbennett at ska dot ac dot za), I have recently built Timba on CentOS, which is a RHEL derivative. The following packages were built from source, in the order listed: 

* [[!format txt """
blitz-0.9.tar.gz    
cfitsio3020.tar.gz  
numarray-1.5.1.tar.gz     
sip-4.5.tar.gz
QScintilla1-1.71-gpl-1.7.tar.gz
PyQt-x11-gpl-3.17.tar.gz  
PyQwt-4.2.2.tar.gz (including patched qwt-4.2 inside that archive)
fftw-3.1.2.tar.gz   
"""]]
The build was exteremely straightforward. You might find a PyQt rpm package, but don't be tempted into installing it, it's wrong. Easier to build from source. 
