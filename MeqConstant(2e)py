{{{
#!python
from Timba.TDL import *
from Timba.Meq import meq

Settings.forest_state.cache_policy = 100;

def _define_forest (ns):

  # create a constant node with value 5
  ns.const << Meq.Constant(5)

  # Now we sum the value of the constant over the number of cells
  # in our domain. Since we have 8 cells (4 x 2) the 'sumup' node
  # has value 40. i.e. we have essentially 'assigned' a value of 5
  # to every cell
  ns.sumup << Meq.Sum(ns.const)

  # The mean value of a group of cells, all of which have the value 5
  # will be 5!
  ns.mean << Meq.Mean(ns.const)

  # the standard deviation will be zero!
  ns.stddev << Meq.StdDev(ns.const)

  # the Meq.ReqSeq (Request Sequencer) node enables us
  # to perform a number of separate requests in sequence.
  # If this node had a parent, it would return the contents
  # of the ns.multiply node, as we give the result_index
  # a value of 2 (zero-based) so we return the contents of the
  # third node.
  ns.reqseq << Meq.ReqSeq(ns.sumup, ns.mean, ns.stddev, result_index=2)

def _test_forest (mqs,parent):

  # we create a time-frequency 'domain' with range 0 to 2 in
  # frequency and  0 to 1 in time. Then we split
  # the domain into a 4 x 2 "cells' array in frequency and
  # time. The frequency range will be split into 4 increments,
  # while the time range will be split into 2 increments.
  
  cells = meq.cells(meq.domain(0,2,0,1),num_freq=4,num_time=2);

  # execute request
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
