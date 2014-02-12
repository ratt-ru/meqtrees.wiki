{{{
#!python
# Tests the Meqtree ParAngle (Parallactic Angle) node
# Copyright: The MeqTree Foundation

# standard preamble
from Timba.TDL import *
from Timba.Meq import meq
from Timba.Meq import meqds

# Timba.TDL.Settings.forest_state is a standard TDL name.
# This is a record passed to Set.Forest.State.
Settings.forest_state.cache_policy = 100;

def _define_forest (ns):
  """define_forest() is a standard TDL name. """;
# set up a sequence of nodes for testing of the ParAngle node

# first define an RA and DEC (in radians)
  ra = 0.0
  dec = 0.0
  ns.ra0 << Meq.Parm(ra,node_groups='Parm')
  ns.dec0 << Meq.Parm(dec,node_groups='Parm')

# then create a MeqComposer containing ra dec children
  ns.RADec <<Meq.Composer(ns.ra0, ns.dec0)


# station positions ITRF X,Y,Z for 'pseudo' VLA telescope 
# for aips++ MVDirection object (units are metres).
  X_pos = -1597262.96
  Y_pos = -5043205.54
  Z_pos = 3554901.34
  ns.x_pos << Meq.Parm(X_pos,node_groups='Parm')
  ns.y_pos << Meq.Parm(Y_pos,node_groups='Parm')
  ns.z_pos << Meq.Parm(Z_pos,node_groups='Parm')

# create a  MeqComposer containing X_pos, Y_pos, Z_pos children
  ns.XYZ <<Meq.Composer(ns.x_pos, ns.y_pos, ns.z_pos)

# we should now be able to create an ParAngle node with X,Y,Z station positions
  ns.ParAngle << Meq.ParAngle(radec=ns.RADec, xyz=ns.XYZ)

# Note: you could also use an observatory name
# ns.ParAngle1 << Meq.ParAngle(radec=ns.RADec, observatory = 'VLA')


def _test_forest (mqs,parent):
  """test_forest() is a standard TDL name. """;

####
# time and frequency domain
# time - cover one day
  t0 = 0.01;
  t1 = 86400.01;

# any old frequency
  f1 =  299792458.0;
  f0 = 0.9*f1;

####
# Make cells array - we will compute Parallactic Angle over a period
# of one day divided into 120 segments

  cells = meq.cells(meq.domain(f0,f1,t0,t1),num_freq=1,num_time=120);

# define request
  request = meq.request(cells,rqtype='e1')

# execute request
  a = mqs.meq('Node.Execute',record(name='ParAngle',request=request),wait=True);

# The following is the testing branch, executed when the script is run directly
# via 'python script.py'
if __name__ == '__main__':
  Timba.TDL._dbg.set_verbose(5);
  ns = NodeScope();
  _define_forest(ns);
  # resolves nodes
  ns.Resolve();

}}}
