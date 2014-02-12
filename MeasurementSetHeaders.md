= Mapping Data From MS Headers to Trees =

Current MS-oriented trees require some information from the MS to function correctly:

 * Station positions
 * Array position (usually set to position of station 1 for simplicity, this is only needed to keep relative UVWs coordinates small, thus retaining a few extra digits of precision.)
 * Phase center

Note that meqserver does not deal with a MS directly, but rather with an abstracted visibility stream (see StreamControl), consisting of a VisHeader record, a number of !VisTile objects, and a footer record. All required information is already present in the VisHeader record -- and is much easier to get at there -- but the issue is still how to move it from the header and into particular nodes '''in a policy-free way'''.

I have implemented a very open-ended mechanism for this. Meqserver now embeds the Python interpreter, and can be directed to run a Python script whenever it receives a visheader. The script then takes care of everything else. See {{{MeqServer/test/meqsolve.g}}} for a working example. More specifically:
 
1. The input record of meqserver (see StreamControl) has one new optional field called {{{python_init}}}. If present, this should give the name (or full path) of a Python script. Here's an example of an input record from {{{meqsolve.g}}}:

{{{
inputrec := [ sink_type = 'ms_in',
              ms_name = msname,
              data_column_name = 'DATA',
              tile_size=5,
              selection = [ channel_start_index=1,channel_end_index=1 ],
              python_init = 'read_msvis_header.py' ];
}}}

2. The Python script is executed, defines a "header handler" function, and registers this function with the kernel.

3. Whenever a visheader is received, the kernel passes it to the handler function, which takes care of updating relevant nodes.

Here is the script activated by {{{meqsolve.g}}}:

{{{#!python
# cvs path: LOFAR/Timba/MeqServer/test/read_msvis_header.py
from Timba import dmi
import meqserver

def setState (node,**fields):
  """helper function to set the state of a node specified by name or
  nodeindex""";
  rec = dmi.record(state=dmi.record(fields));
  if isinstance(node,str):
    rec.name = node;
  elif isinstance(node,int):
    rec.nodeindex = node;
  else:
    raise TypeError,'illegal node argumnent';
  # pass command to kernel
  meqserver.mqexec('Node.Set.State',rec);

def processVisHeader (hdr):
  """handler for the visheader""";
  # phase center
  (ra0,dec0) = hdr.phase_ref;
  setState('ra0',value=ra0);
  setState('dec0',value=dec0);
  # antenna positions
  pos = hdr.antenna_pos;
  if pos.rank != 2 or pos.shape[0] != 3:
    raise ValueError,'incorrectly shaped antenna_pos';
  nant = pos.shape[1];
  coords = ('x','y','z');
  for iant in range(nant):
    sn = str(iant+1);
    # since some antennas may be missing from the tree,
    # ignore errors
    try:
      for (j,label) in enumerate(coords):
        setState(label+'.'+sn,value=pos[j,iant]);
    except: pass;
  # array reference position
  for (j,label) in r
  enumerate(coords):
    setState(label+'0',value=pos[j,0]);

# register the handler with meqserver
meqserver.add_header_handler(processVisHeader);
}}}

The handler function simply picks apart the visheader, and issues Node.Set.State commands to assign values to specific nodes (which in this case are assumed to be !MeqConstants; !MeqParms would require minor changes to the script.)

Some further notes on this:

 * This script is not coupled to a specific MS -- all MS's yield visheaders of the same layout, defining a phase center and a 3xN array of antenna positions -- but it is coupled to {{{meqsolve.g}}}, or rather, the node naming convention employed therein. Hence there is no such beast as a globally applicable script; each tree generation scheme will require its own adaptation.

 * It is a simple matter to embed such a script as a string in the forest state record. (Still to be implemented, but relatively trivial). This makes a forest entirely self-contained.

 * Once Python tree generation works, this solution will integrate with it in a very elegant way.

A further point to ponder is the following. We can now execute arbitrary Python code directly inside the kernel! With a bit more interface work, Python can be allowed to talk directly to the forest and to C++ nodes. This can eventually become a very powerful tool for embedding all sorts of intelligence (which C++ is notoriously poor at) directly inside the kernel. We should be moving closer to a situation where C++ is only used for the "heavy lifting" (i.e. node implementation), and all the messy details are taken care of from Python.
