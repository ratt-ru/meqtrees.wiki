{{{
#!python
# script_name = 'MatrixExample.py'

# Short description:
#   Some simple examples of matrix operations

from Timba.TDL import *
from Timba.Meq import meq

# Timba.TDL.Settings.forest_state is a standard TDL name.
# This is a record passed to Set.Forest.State.
Settings.forest_state.cache_policy = 100;

def _define_forest (ns):
  """define_forest() is a standard TDL name. When a forest script is
  loaded by, e.g., the browser, this method is automatically called to
  define the forest. The 'ns' argument is a NodeScope object in which
  the forest is to be defined, usually this is simply the global scope.
  """;

  #  create matrix with contents 2 3
  #                             -1 4
  ns.matrix << Meq.Matrix22(2, 3, -1, 4)

  # create inverted matrix with contents 4/11  -3/11
  #                                      1/11   2/11
  ns.invert << Meq.MatrixInvert22(ns.matrix)


  # the  matrix matrix1 = 2 4
  #                       1 2
  # cannot be inverted and indeed ns.invert1 has 'inf'
  # as its contents
  ns.matrix1 << Meq.Matrix22(2, 4, 1, 2)
  ns.invert1 << Meq.MatrixInvert22(ns.matrix1)

  # we define matrices  A = 1 4   B = -2 5    C = 2 3
  #                         6 3        1 6        4 5
  ns.A << Meq.Matrix22(1,4,6,3)
  ns.B << Meq.Matrix22(-2,5,1,6)
  ns.C << Meq.Matrix22(2,3,4,5)
  ns.multiply << Meq.MatrixMultiply(ns.A,ns.B,ns.C)
  # the contents of ns.multiply is the matrix  120  151
  #                                            174  213
  # which tells us that Meq.MatrixMultiply does matrix
  # multiplication in the order (AB)C  i.e. in the
  # sequence left to right

  # the Meq.ReqSeq (Request Sequencer) node enables us
  # to perform a number of separate requests in sequence.
  # Each child is activated only after the previous child
  # has returned. If this node had a parent, it would return the 
  # contents of the ns.multiply node, as we give the result_index
  # a value of 2 (zero-based) so we return the contents of the  
  # third node.  
  ns.reqseq << Meq.ReqSeq(ns.invert, ns.invert1, ns.multiply, result_index=2)

def _test_forest (mqs,parent):
  """test_forest() is a standard TDL name. When a forest script is
  loaded by, e.g., the browser, and the "test" option is set to true,
  this method is automatically called after define_forest() to run a
  test on the forest. The 'mqs' argument is a meqserver proxy object.
  """;
  # create any old domain ...
  cells = meq.cells(meq.domain(0,2,0,1),num_freq=8,num_time=4);
  # create simple request
  request = meq.request(cells,rqtype='e1')
  a = mqs.meq('Node.Execute',record(name='reqseq',request=request),wait=True);


# The following is the testing branch, executed when the script is run directly
# via 'python script.py'

if __name__ == '__main__':
#  from Timba.Meq import meqds
  Timba.TDL._dbg.set_verbose(5);
  ns = NodeScope();
  _define_forest(ns);
  # resolves nodes
  ns.Resolve();
}}}
