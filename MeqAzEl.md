
A MeqAzEl node transforms Right Ascension and Declination coordinates (first child - normally a [[MeqComposer|MeqComposer]] with RA and Dec as children) into observed Azimuth(North through East)and Elevation.Since azimuth and elevation are dependent on the location on the Earth where a source is observed, you must provide this mode with a location. This can be done in two ways. If you instantiate the node with the name of an observatory known to aips++, then the location of the observatory, in ITRF coordinates, is used for the transformation. If you do not supply the node with an observatory name, then you must supply the ITRF cooordinates of the station location (second child - normally a [[MeqComposer|MeqComposer]] with ITRF X, Y and Z as children). Since modern synthesis telescopes may consist of stations hundreds of kilometres apart, you will (at least theoretically) improve your analysis by computing azimuth and elevation on a station by station basis rather than using a single 'observatory' position.  

A MeqAzEl node can be set up by specifying the following field in its init-record: 
[[!table header="no" class="mointable" data="""
 **field**  |   **description** 
observatory |  name of observatory
"""]]

The name of the observatory can presently be any one of ALMA ARECIBO ATCA BIMA CLRO DRAO DWL GB GBT GMRT IRAM PDB  IRAM_PDB JCMT MOPRA MOST NRAO12M NRAO_GBT PKS VLA VLBA WSRT.  

See the [[MeqAzEl.py|MeqAzEl.py]] script for examples of using this node with either the `observatory' field or an ITRF (XYZ) equivalent. 
