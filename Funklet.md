== Funklet ==

A Funklet is a general parameterization for a meqparm. At this moment only the ["Polc"] and the PolcLog are available. 

For reference: the polc coeff have the following meaning:

      v(f,t) = c,,00,, + c,,01,,t + c,,10,,f + c,,11,,f t + c,,02,,t^2^ + c,,20,,f^2^ + ....

You can set the solvability mask:

 * '''coeff_mask''' : array of bool with same size as coeff. Eg. [[F,F,T],[F,F,F]] will only solve for the C02 coefficient.




