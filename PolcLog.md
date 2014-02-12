

## PolcLog

The PolcLog is an extension to ["Polc"]. Instead of a polynomial with n x m coefficients :  

   * v(f,t) = c<sub>00</sub> + c<sub>01</sub>t + c<sub>10</sub>f + c<sub>11</sub>f t + c<sub>02</sub>t<sup>2</sup> + c<sub>20</sub>f<sup>2</sup> + .... 
it replaces f, t with ->  <sup>10</sup>log(f/l<sub>0</sub>) , <sup>10</sup>log(t/l<sub>0</sub>). 

To create a PolcLog from glish call: 
[[!format txt """
my_logpolc:=meq.polc(my_array,class='MeqPolcLog');
"""]]
Per default the transformation is applied both on the frequency and time axis (and no other axis) and l<sub>0</sub> = 1. The user can define its own set of axes and scales by defining the record **axis_list**, eg.:
[[!format txt """
my_logpolc.axis_list = {freq=3.}
"""]]
 or:
[[!format txt """
my_logpolc.axis_list = {freq=3.,time=0}
"""]]
will leave time unchanged and use l<sub>0</sub>=3 for frequency.  

The scales are stored in the [[ParmTable|ParmTable]] in the column 'LScale', at the moment only time/freq is supported. 

This class can be used as an example class to define other functions on the axis. 
