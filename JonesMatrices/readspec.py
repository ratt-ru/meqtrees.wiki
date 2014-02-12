from Timba.TDL import *
from Timba import pynode
from Timba import dmi
from Timba import utils
from Timba.Meq import meq
import math
import numpy as num
import pyfits,os,sys

import inspect

Settings.forest_state.cache_policy = 100;

_dbg = utils.verbosity(0,name='test_pynode');
_dprint = _dbg.dprint;
_dprintf = _dbg.dprintf;

# some GUI options
TDLCompileOption("elem","How many FPA elements?",["2","4","8","16","60"]);
TDLCompileOption("source","ACM file",["acmH1.txt"]);
#TDLCompileOption("x0_inp","centre x",[0.0]);
#TDLCompileOption("y0_inp","centre y",[0.0]);

# useful constant: 1 deg in radians
DEG = math.pi/180.;
ARCMIN = DEG/60;

def NINT(a):
  if (a<0):
    nint=int(a-.5)
  else:
    nint=int(a+.5)

  return nint

class MyNode (pynode.PyNode):

  # An __init__ method is not necessary at all. If you do define your 
  # own for some reason, make sure you call pynode.PyNode.__init__() 
  # as done below
  def __init__ (self,*args):
    print "Initialising"
    pynode.PyNode.__init__(self,*args);
    self.set_symdeps('domain');

  def update_state (self,mystate):
    # mystate is a magic "state helper" object is used both to set up
    # initial/default state, and to update state on the fly later.
    
    # This does the following:
    #  - checks the incoming state record for field 'a'
    #  - if present, sets self.a = staterec.a
    #  - if not present but we're initializing the node, sets self.a = 3,
    #    and also sets staterec.a = 3 on the C++ side
    #  - if not present and not initializing, does nothing
    mystate('filename','geen filenaam gegeven');
    mystate('column',0);

    print "Filename :"+str(self.filename)
    print "Column :"+str(self.column)

  def get_result (self,request,*children):
    #print "starting with get_result",children
    if len(children):
      raise TypeError,"this is a leaf node, no children expected!";
    # make value of same shape as cells
    #print "REQUEST:",request
    cells = request.cells;
    nr_freq = len(cells.grid.freq);
    #print cells.grid.freq
    spectrum = ReadConvCols(file=self.filename,elem=elem,col_nr=self.column);
    print spectrum
    print "SPECTRUM.SHAPE:",spectrum.shape
    #flat = value.getflat();   # 'flat' reference to array data
    #for i in range(len(flat)): 
    #  flat[i] = pos[i][0][self.coord_index];
    res = meq.result(0,cells);
    vellsets =[];
    value = meq.vells((1,nr_freq));
    print "VALUE.SHAPE:",value.shape
    value[0,:]=spectrum[:];
    vellsets.append(meq.vellset(value));
    res.vellsets=vellsets;
    #    return meq.result(meq.vellset(value),cells);
    return res;

def ReadConvMatrix (file,elem):
  #format of file:
  #frequency real(acm11) imag(acm11) real(acm12) imag(acm12) \
  #real(acm21) imag(acm21) real(acm22) imag(acm22)
  #
  #seems extendible to N elements
  #print file
  elem=int(elem)
  infile=open(file,'r')
  all=infile.readlines()
  infile.close
  hekje=int(0)
  for eachline in all:
    if (eachline.strip()[0]=="#"):
	hekje=hekje+1
  scans=len(all)-hekje
  data_in=num.zeros([elem*elem*2+1,scans],float)
  j=0
  #print "shape of data_in"
  #print data_in.shape
  for eachline in all:
      if (eachline.strip()[0]<>"#"):
          splitline=eachline.split()
	  #print "j = "+str(j)
	  #print eachline
	  #print data_in.shape
	  for i in range(elem*elem*2+1):
	      #print "i,j = "+str(i)+', '+str(j)
              data_in[i][j]=float(splitline[i])
          j=j+1

  return data_in

def ReadConvCols (file,elem,col_nr):
  #format of file:
  #frequency real(acm11) imag(acm11) real(acm12) imag(acm12) \
  #real(acm21) imag(acm21) real(acm22) imag(acm22)
  #
  #seems extendible to N elements

  elem=int(elem)
  infile=open(file,'r')
  all=infile.readlines()
  infile.close
  hekje=int(0)
  for eachline in all:
    if (eachline.strip()[0]=="#"):
	hekje=hekje+1
  scans=len(all)-hekje
  data_in=num.zeros([elem*elem*2+1,scans],float)
  j=0
  #print "shape of data_in"
  #print data_in.shape
  for eachline in all:
      if (eachline.strip()[0]<>"#"):
          splitline=eachline.split()
	  #print "j = "+str(j)
          for i in range(elem*elem*2+1):
              data_in[i][j]=float(splitline[i])
          j=j+1

  wanted_col=data_in[col_nr]
  return wanted_col

def _define_forest (ns,**kwargs):
  nr_elem=int(elem)

  for i in range(nr_elem):
	#weights for all Focal Plane Antennas start at 1.0
	ns.w(i) << Meq.Parm(1.)

  for i in range(nr_elem*nr_elem*2):
    ns.spec(i) << Meq.PyNode(filename=source,column=i+1,\
                               class_name="MyNode",module_name=__file__);

  l=0
  for i in range(nr_elem):
    for k in range(nr_elem):
      ns.acm(i)(k)<<Meq.ToComplex(ns['spec:'+str(l)],ns['spec:'+str(l+1)])
      l=l+2;

  for i in range(nr_elem):
    ns.weightedspec(i)<< ns['w:'+str(i)]*ns['acm:'+str(i)+":"+str(i)]
 
  total=ns.total<<Meq.Add(*[ns.weightedspec(i) for i in range(nr_elem)])

  dummyroot=ns.dummyroot<<Meq.Add(*[total,ns['acm:0:1'], ns['acm:1:0']])


def _test_forest (mqs,parent,**kwargs):
  from Timba.Meq import meq
  elements=int(elem)
  acm=ReadConvMatrix(source,elements)
  min_freq=min(acm[0][:])
  max_freq=max(acm[0][:])
  num_points=len(acm[0][:])
  #print "Min freq: %e, max freq: %e" %(min_freq,max_freq)
  cells = meq.cells(meq.domain(min_freq,max_freq,0,1),num_freq=num_points,num_time=1);  
  request = meq.request(cells,rqtype='ev');
  #mqs.execute('total',request);
  mqs.execute('dummyroot',request);
 
if __name__ == '__main__':
#  from Timba.Meq import meqds 
  Timba.TDL._dbg.set_verbose(5);
  ns = NodeScope();
  _define_forest(ns);
  # resolves nodes
  ns.Resolve();
