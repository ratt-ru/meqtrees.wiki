# Transition Notes For MeqTrees 1.3

As of Feb 2014, we've moved the MeqTrees repositories to github, and made some changes to the build system. These notes are meant to summarize the major differences for those used to the old way of doing things. See [[BuildFromSource]] for full details.

## Git vs. Subversion

We're now using `git` as the version control mechanism rather than `svn`. There are many good reasons to make the transition. This page is a crash course in git for svn users: http://git.or.cz/course/svn.html

In a nutshell, these are the main changes:

* `git clone URL` instead of `svn co URL` to download a remote repository to your local disk

* `git pull` instead of `svn up` to update to the latest revision

* `git commit -a` followed by `git push` instead of `svn commit` to commit changes.

* `git add FILENAME` adds new files to the repository, just like `svn add`

## Updated repository structure

The repository URLs are of course completely different, and we have split out some packages into separate repositories. See [''BuildFromSource''] for a complete list of the new repositories. 

In particular, some pathnames have changed, for example:

* Timba -> meqtrees-timba
* Cattery -> meqtrees-cattery/Cattery

etc.


