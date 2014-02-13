from Timba.TDL import *
from Meow import Context

import random
import math

import ErrorGens


DEG = math.pi/180.;
ARCMIN = DEG/60;
ARCSEC = DEG/3600;

def EMBR_beam (E,lm,*dum):
  """computes a gaussian beam for the given direction
  'E' is output node
  'lm' is direction (2-vector node)
  """
  ns = E.Subscope();
  ns.lmsq << Meq.Sqr(lm);
  ns.lsq  << Meq.Selector(ns.lmsq,index=0);
  ns.msq  << Meq.Selector(ns.lmsq,index=1);
  E << Meq.Sin(2*math.pi*Meq.Sin(ns.lsq+ns.msq)*array_size*Meq.Freq()/3e08)/(2*math.pi*Meq.Sin(ns.lsq+ns.msq)*array_size*Meq.Freq()/3e08);
  return E;
# this beam model is not per-station
EMBR_beam._not_per_station = True;

def compute_jones (Jones,sources,stations=None,pointing_offsets=None,**kw):
  """Computes beam gain for a list of sources.
  The output node, will be qualified with either a source only, or a source/station pair
  """;
  stations = stations or Context.array.stations();
  ns = Jones.Subscope();
  # are pointing errors configured?
  if pointing_offsets:
    # create nodes to compute actual pointing per source, per antenna
    for p in Context.array.stations():
      for src in sources:
        lm = ns.lm(src.direction,p) << src.direction.lm() + pointing_offsets(p);
        beam_model(Jones(src,p),lm,p);
  # no pointing errors
  else:
    # if not per-station, use same beam for every source
    if beam_model._not_per_station:
      for src in sources:
        beam_model(Jones(src),src.direction.lm());
        for p in Context.array.stations():
          Jones(src,p) << Meq.Identity(Jones(src));
    else:
      for src in sources:
        for p in Context.array.stations():
          beam_model(Jones(src,p),src.direction.lm(),p);
  return Jones;

_model_option = TDLCompileOption('beam_model',"Beam model",
  [EMBR_beam]
);

_embr_option_menu = TDLCompileMenu('Embrace beam model options',
  TDLOption('array_size',"Array size ",[1,10,20],more=float)
);

def _show_option_menus (model):
  _embr_option_menu.show(model==EMBR_beam);

_model_option.when_changed(_show_option_menus);
