
A "null" [[VellSet|VellSet]] corresponds to a constant null value. Null [[VellSets|VellSets]] are represented as follows: 

* As a [[VellSet|VellSet]] with no main value (perturbed values are ignored, and should not be present). This is also called a [[MissingValue|MissingValue]]. 
* A [[VellSet|VellSet]] with a scalar 0 main value, and no perturbed values. 
Some examples: 

* A [[MeqConstant|MeqConstant]] or a non-solvable [[MeqParm|MeqParm]] initialized with a value of 0 will always return a null [[VellSet|VellSet]].  
* A solvable [[MeqParm|MeqParm]] will return a "non-null" [[VellSet|VellSet]] even if its current value is 0, since perturbed values are present.  
* A [[MeqSpigot|MeqSpigot]] with missing data will return ["[[MissingValue|MissingValue]]"]s for missing data elements. 
Note that it is possible to generate [[VellSets|VellSets]] that effectively have a zero value, but are not considered a null. For example, if the main value is a time-freq-variable ["Vells"] filled with zeroes, it is not an true "null" [[VellSet|VellSet]] even if it behaves like a null in all calculations. If this becomes a problem later on, we'd have to create some kind of "reducer" node that recognizes these situations and converts the [[VellSets|VellSets]] to real "nulls".  

The main difference between a "null" [[VellSet|VellSet]] and a regular [[VellSet|VellSet]] filled with zeroes is the treatment of flags by Function nodes. This is described in [[FlagManagement|FlagManagement]]. 
