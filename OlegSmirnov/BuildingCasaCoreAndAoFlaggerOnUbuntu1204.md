
Trying to install AOFlagger (2.2) on a brand-new Ubuntu 12.04 server machine, ran into a few issues so decided to start documenting. 

For starters, casacore-1.5 seems to be required. Let's build that and put it into /usr/local/casacore-1.5 (since I don't want interference with the meqtrees-required casacore). 

* [[!format txt """
### prerequisities
apt-get install gfortran flex bison

### in the casacore source dir:
mkdir build ; cd build
cmake .. -DCMAKE_INSTALL_PREFIX=/usr/local/casacore-1.5
make # -j16
make install
"""]]
Then for AOFlagger: 

* [[!format txt """
### prerequisities (as per Andre's page, but liblapack3gf rather than liblapack3) 
apt-get install libfftw3-dev libboost-dev libboost-date-time-dev libboost-filesystem-dev libboost-system-dev libboost-signals-dev libboost-thread-dev libxml2-dev liblapack3gf libcfitsio3 libgtkmm-2.4-dev cmake libpng12-dev

### in the aoflagger source dir
mkdir build ; cd build

### just to make sure I'm using the right casacore, as installed above
cmake .. -DCMAKE_INSTALL_PREFIX=/usr/local -DCASA_INCLUDE_DIR=/usr/local/casacore-1.5/include/casacore/ -DCASA_MS_LIB=/usr/local/casacore-1.5/lib/libcasa_ms.so -DCASA_TABLES_LIB=/usr/local/casacore-1.5/lib/libcasa_tables.so -DCASA_CASA_LIB=/usr/local/casacore-1.5/lib/libcasa_casa.so -DCASA_MEASURES_LIB=/usr/local/casacore-1.5/lib/libcasa_measures.so
"""]]
This results in some linking errors: 

* [[!format txt """
Linking CXX executable rfigui
libaoflagger.a(strategyreader.cpp.o): In function `rfiStrategy::StrategyReader::StrategyReader()':
strategyreader.cpp:(.text+0x1944): undefined reference to `xmlCheckVersion'
libaoflagger.a(strategyreader.cpp.o): In function `rfiStrategy::StrategyReader::parseAction(_xmlNode*)':
strategyreader.cpp:(.text+0x444a): undefined reference to `xmlGetProp'
strategyreader.cpp:(.text+0x4519): undefined reference to `xmlFree'
libaoflagger.a(strategyreader.cpp.o): In function `rfiStrategy::StrategyReader::CreateStrategyFromFile(std::basic_string<char, std::char_traits<char>, std::allocator<char> > const&)':
strategyreader.cpp:(.text+0x6c09): undefined reference to `xmlReadFile'
strategyreader.cpp:(.text+0x6c1e): undefined reference to `xmlDocGetRootElement'
strategyreader.cpp:(.text+0x6ca1): undefined reference to `xmlGetProp'
strategyreader.cpp:(.text+0x6cc4): undefined reference to `xmlFree'
strategyreader.cpp:(.text+0x6cd1): undefined reference to `xmlGetProp'
strategyreader.cpp:(.text+0x6cf3): undefined reference to `xmlFree'
strategyreader.cpp:(.text+0x6d49): undefined reference to `xmlFreeDoc'
libaoflagger.a(strategyreader.cpp.o): In function `rfiStrategy::StrategyReader::~StrategyReader()':
strategyreader.cpp:(.text+0x1971): undefined reference to `xmlCleanupParser'
collect2: ld returned 1 exit status
"""]]
The symbols come from libxml2, which is most assuredly installed. After some digging, traced the problem to the following link line: 

* {{{/usr/bin/c++ -Wall -DNDEBUG -funroll-loops -msse2 -O3 -march=native CMakeFiles/rfigui.dir/rfigui.cpp.o -o rfigui -rdynamic -lboost_thread-mt -lboost_system-mt -lboost_filesystem-mt -lboost_date_time-mt -lfftw3 /usr/local/casacore-1.5/lib/libcasa_ms.so /usr/local/casacore-1.5/lib/libcasa_tables.so /usr/local/casacore-1.5/lib/libcasa_casa.so /usr/local/casacore-1.5/lib/libcasa_measures.so -llapack -lcfitsio libaoflagger.a libaoflaggergui.a -lgtkmm-2.4 -latkmm-1.6 -lgdkmm-2.4 -lgiomm-2.4 -lpangomm-1.4 -lgtk-x11-2.0 -lglibmm-2.4 -lcairomm-1.0 -lsigc-2.0 -lgdk-x11-2.0 -latk-1.0 -lgio-2.0 -lpangoft2-1.0 -lpangocairo-1.0 -lgdk_pixbuf-2.0 -lcairo -lpango-1.0 -lfreetype -lfontconfig -lgobject-2.0 -lglib-2.0 -Wl,-Bstatic -lxml2 libaoflagger.a -Wl,-Bdynamic -lboost_thread-mt -lboost_system-mt -lboost_filesystem-mt -lboost_date_time-mt -lfftw3 /usr/local/casacore-1.5/lib/libcasa_ms.so /usr/local/casacore-1.5/lib/libcasa_tables.so /usr/local/casacore-1.5/lib/libcasa_casa.so /usr/local/casacore-1.5/lib/libcasa_measures.so -llapack -lcfitsio -Wl,-rpath,/usr/local/casacore-1.5/lib: 
}}} 

Notice how libaoflagger.a appears TWICE -- the second time directly after -lxml2. Swapping libaoflagger.a and -lxml2 around solves the link problem (i.e. running the link command manually in `./src`). Flagged this with Andre, should be fixed for the next release. 
