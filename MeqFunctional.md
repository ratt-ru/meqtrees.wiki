== MeqFunctional ==

This node uses Aips++ compiledFunction to apply any kind of function from its children. The initrec needs to have the following fields:

 * '''function''': string in the form "x0 + x1 ..."  See Aips++ documentation. 
 * '''child_map''': vector of records, 1 entry per dimension of your function. first entry refers to x0, second to x1 etc.
  Each record contains two fields:
   * '''child_num''': the number of the child
   * '''index''': vector of ints giving the tensor_index of child child_num. Eg. [0,1]. 


A python interface to ease the definition of the MeqFunctional will be written soon...


   
