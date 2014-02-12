TRUT stands for Timba Reduction & Unit Testing. It is an automated testing system for !MeqTrees. The point of TRUT is to have a very quick and easy way of checking if something is broken. Testing is the unsexy, hairy underbelly of software development, so I have tried to make TRUT as simple to use as possible. It is now your responsibility to provide test specifications for your own scripts (see below).

= How it works =

To start testing, type

  {{{ $ trut }}}

This will scan all the directories under the current one for files named {{{TRUT}}}. Each {{{TRUT}}} file specifies one or more tests to be executed. To run all possible tests, you need to invoke `trut` directly under `~/Timba`, since this will find all the `TRUT` files checked into subversion. If you just want to run the tests specific to a directory, run `trut` in that directory.

As TRUT runs, you will see output similar to the following:

 {{{ $ trut 
  File /home/oms/Timba/doc/Courses/Workshop2007/ME1/TRUT: start
    TDLScript demo2-predict-ps-image.py: compile                       [OK]
    TDLScript demo1-predict-ps.py: compile                             [OK]
    TDLScript demo3-predict-ps-gain.py: compile                        [OK]
  File /home/oms/Timba/doc/Courses/Workshop2007/ME1/TRUT: finish       [OK]
  File /home/oms/Timba/doc/Courses/Workshop2007/ME2/TRUT: start
    TDLScript demo1-predict-nps.py: compile                            [OK]
    TDLScript example2-nps-meow.py: compile                            [OK]
  ...
TrutBatchRun :                                                         [OK]
$
}}}

...indicating that all the tests are successful. If anything fails, you will see a "[FAIL]" message instead. At present (31/05/2007) the only type of test available is compiling a TDL script, but the system is extensible, so I will be adding more tests in the future (i.e. running TDL jobs, verifying results, etc.)

The console output of `trut` is designed to be minimal, so that you can easily see what things have gone wrong, and where. All the gory details are dumped to log files. In the directory where you have started `trut`, you will find the files {{{Trut.log}}} and {{{Trut.full.log}}}. The former contains an abbreviated log, the latter contains a complete log of all the tests. Also, in each subdirectory where a `TRUT` file is found, it will generate {{{trut.log}}} and {{{trut.full.log}}}, containing extracts of the testing log specific to that directory.

There are a number of useful command-line options to `trut` described here: ["TRUT/InvokingTrut"]. Perhaps the most useful one is {{{-j}}}''N'', which tells `trut` to run ''N'' tests on parallel. Try {{{trut -j4}}} on birch or cedar to make it go much faster.

= What you need to do =

== Setting up tests ==

You need to make {{{TRUT}}} files for your own scripts, so that they are included in the system-wide testing. This is very easy to do: simply run

  {{{ $ trutify }}}

in every directory where you have some TDL scripts (under {{{Timba/WH}}}, presumably). This will scan your *.py files, and generate a `TRUT` file containing the test specification. The run `trut` to try out your new tests. If some of your scripts are failing, then you '''must''' either fix them, or remove them from the `TRUT` file. Finally, check your `TRUT` file into subversion.

The structure of `TRUT` files is self-explanatory; more details here: ["TRUT/WritingTrutFiles"].

== Running the tests ==

'''EVERY TIME''' you intend to commit some code changes that may have impact on other people, '''PLEASE''' run `trut` under `~/Timba` to see if you have broken anything. Since this is such an easy operation, there's absolutely no excuse for checking in broken code anymore (or at least, broken code that would have been caught by existing Trut tests.)

== Maintaining a proper set of tests ==

1. It is '''your resposibility''' to check in `TRUT` files for your scripts, and to keep them working. When checking in changes to the core system, I will be relying solely on Trut to tell me if things still work properly. Therefore, if I happen to break someone's script that is not listed in a `TRUT` file, I will no longer feel any guilt or embarrassment about it whatsoever. 

2. Conversely, it is in your interest to ensure that everything listed in your `TRUT` files actually does work. Obviously, a testing system can only be useful if the tests themselves are not broken, otherwise it'll just be crying wolf all the time. If there's any broken scripts that you do not intend to fix, '''remove''' them from your `TRUT` file. If I come across any `TRUT` files that contain broken tests, I'll simply rename them to {{{TRUT.broken}}} (after establishing that I'm not the one breaking them, of course) so that they're not included in system-wide testing anymore --- which means that other scripts of yours are no longer being tested, which brings us back to point 1 above.
