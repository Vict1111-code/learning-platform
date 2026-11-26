## make-it-better

### Instructions

Create the files and directories so that when you use the command `ls` below, the output will look like this :

```console
$ TZ=utc ls -l --time-style='+%F %R' | sed 1d | awk '{print $1, $6, $7, $8, $9, $10}'
dr-------x 1986-01-05 00:00 0
-r------w- 1986-11-13 00:01 1
-rw----r-- 1988-03-05 00:10 2
lrwxrwxrwx 1990-02-16 00:11 3 -> 0
-r-x--x--- 1990-10-07 01:00 4
-r--rw---- 1990-11-07 01:01 5
-r--rw---- 1991-02-08 01:10 6
-r-x--x--- 1991-03-08 01:11 7
-rw----r-- 1994-05-20 10:00 8
-r------w- 1994-06-10 10:01 9
dr-------x 1995-04-10 10:10 A
$
```
**Note:** In order to run the command given in the example above, on ***Mac operating systems***, it is necessary to install the [GNU Core Utilities](https://en.wikipedia.org/wiki/GNU_Core_Utilities).
After installing the command will be slightly different like so: 
```console 
$ TZ=utc gls -l --time-style='+%F %R' | sed 1d | awk '{print $1, $6, $7, $8, $9, $10}'
```
The mode from line 4 may look different, for example like:
```console
lrwxr-xr-x 1990-02-16 00:11 3 -> 0
```

Once it is done, use the command below to create the file `done.tar` to be submitted.

```console
$ tar -cf done.tar *
$ ls
0  1  2  3  4  5  6  7  8  9  A  done.tar
$
```

**Only `done.tar` should be submitted.**

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Intermediate (editorial classification).
- **Tech stack:** Unix shell, Bash, GitHub, GNU shell utilities; follow the original command constraints.
- **Skills and concepts:** Filesystem types, Unix permission bits, symlinks, absolute modification timestamps, timezone-sensitive listing and tar archives.
- **Prerequisites:** `cl-camp1`, `cl-camp2`, `cl-camp7`, `chmod`, `touch`, `ln -s`, `ls -l` and working in directories.
- **Expected learning outcomes:** Reproduce the complete set of listed entries `0` through `9` and `A`, with specified types, modes and UTC timestamps, then submit only the `done.tar` archive.
- **Validation and edge cases:** Run the exact supplied `TZ=utc ls -l --time-style='+%F %R' | sed 1d | awk ...` inspection command. Check that item `3` is a symbolic link to `0`, and confirm `tar -tf done.tar` contains the intended entries, with archive metadata preserved.

### Portability and verification notes

Run this in a dedicated temporary Unix filesystem directory, not in the Git repository's root. Git does not track arbitrary Unix permission bits or modification timestamps, so uploading the individual entries to GitHub would not preserve the original challenge's full filesystem contract; the tar archive is the required artifact. Symbolic-link display modes may differ by platform, as the original source notes.

## Learning Resources

- [GNU chmod reference](https://www.gnu.org/software/coreutils/manual/html_node/chmod-invocation.html)
- [GNU touch reference](https://www.gnu.org/software/coreutils/manual/html_node/touch-invocation.html)
- [GNU tar reference](https://www.gnu.org/software/tar/manual/)
- [GNU ln reference](https://www.gnu.org/software/coreutils/manual/html_node/ln-invocation.html)

---

**Navigation:** [↑ Quest 1](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
