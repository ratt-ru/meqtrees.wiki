== PolcLog ==

The PolcLog is an extension to ["Polc"]. Instead of a polynomial with n x m coefficients : 

  v(f,t) = c,,00,, + c,,01,,t + c,,10,,f + c,,11,,f t + c,,02,,t^2^ + c,,20,,f^2^ + ....


it replaces f, t with ->  ^10^log(f/l,,0,,) , ^10^log(t/l,,0,,).


To create a PolcLog from glish call: {{{
my_logpolc:=meq.polc(my_array,class='MeqPolcLog');
}}}


Per default the transformation is applied both on the frequency and time axis (and no other axis) and l,,0,, = 1. The user can define its own set of axes and scales by defining the record '''axis_list''', eg.:{{{
my_logpolc.axis_list = {freq=3.}
}}} or:{{{
my_logpolc.axis_list = {freq=3.,time=0}
}}}
will leave time unchanged and use l,,0,,=3 for frequency. 

The scales are stored in the ParmTable in the column 'LScale', at the moment only time/freq is supported.
 



This class can be used as an example class to define other functions on the axis.




