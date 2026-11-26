## login

![TRON: Legacy](tron.jpg)

> In the movie _TRON: Legacy_, Linux is rebranded "SolarOS" in reference to [Solaris](<https://en.wikipedia.org/wiki/Solaris_(operating_system)>), another Unix OS

---

Start the VM to boot the previously installed Debian system.

Do the following for both a user and the [superuser](https://en.wikipedia.org/wiki/Superuser) (`root`) :

- Login in the console
- Clear the console using the keyboard shortcut
- Change the password to this : `michelle`
- Show the command history using five keystrokes or less (using autocompletion)
- Log out using the keyboard shortcut

### Just numbers

Login as [`root`](https://en.wikipedia.org/wiki/Superuser) on the third [Linux console](https://en.wikipedia.org/wiki/Linux_console).

Check the Internet connectivity with the command `ping google.com`.
After a few hops, interrupt the program with : <kbd>Ctrl</kbd> + <kbd>C</kbd>.

Behind every name in a computer system there is a number (ID, index, address, etc) :

- User identifier
  - `root` → `0`
  - `student` → `1000`
- IP address
  - google.com → 216.58.214.14 (quad-dotted notation) → `3627734542`
  - tencent.com → 117.169.101.44 (quad-dotted notation) → `1974035756`
- File inode
  - `/etc/fstab` → `44696029`
  - `.profile` → `59639363`
- Port
  - `HTTP` → `80`
  - `HTTPS` → `443`
- Process identifier
  - `cron` → `254`

Names exist because they are human readable, but behind the scenes they are converted into numbers, unique in their namespace :

- A domain name can have several IP addresses, but an IP address can only identify one domain name
- Several processes may have the same name, but a PID identifies a single process

Find the commands to get :

- the inode of a specific file
- the current user ID
- the PID of a program, for example `bash`

---

## Reconstruction learning guide

> Editorial supplement: the original 01edu instructions above and [canonical peer audit](./audit/README.md) remain unchanged. This guide provides safe learning/testing context, not an official solution or replacement grading criteria.

### Prerequisites

[Linux](../linux/README.md): an installed, bootable Debian guest. Basic terminal navigation and keyboard shortcuts.

### Skills, Tech Stack & Concepts

- **User administration:** Console login and logout as regular user and `root`, password changes, shell history recall, console switching and identification of UID, PID and inode values.
- **Networking context:** DNS name resolution, IPv4 addresses, ICMP `ping` and process interruption with Ctrl+C; distinguish the roles of DNS, network interface addresses and process IDs.
- **Assessment:** The original audit checks that both account passwords are changed to the specified value and that the learner can display a file inode, current UID and a program PID.

### Suggested implementation milestones

1. Boot the Debian VM and practice console login as both the ordinary user and root; identify their distinct permissions.
2. Practice clearing a console, changing passwords, recalling command history in five keystrokes or less, logging out and switching to the third Linux virtual console.
3. Test name resolution and network connectivity inside the isolated guest, stopping a bounded `ping` with Ctrl+C.
4. Discover UID, PID and inode inspection commands using local manual/help documentation rather than memorizing example numeric values.
5. Demonstrate the [original peer audit](./audit/README.md) from fresh sessions.

### Independent test matrix

- [ ] Regular-user and root logins work independently; changes to both passwords satisfy the historic exercise.
- [ ] History recall and logout/console shortcuts work from the actual text console.
- [ ] Inspect the current numeric UID, a shell's PID and a named file's inode; explain the distinct namespaces.
- [ ] Network/DNS connectivity can be checked and ping interrupted without leaving a runaway process.

### Source and dependency caveats

The original explicitly assigns the same **weak training password** to user and root. Use it **only in the disposable isolated course VM** to reproduce the audit; never use it for a real server, external account or reusable privileged VM. Original IP addresses, inode numbers and PIDs are examples that can change over time, host or execution. The source implies that one IPv4 address belongs to just one domain name; real DNS and virtual hosting permit many-to-many mappings—treat that sentence as a simplified historical explanation, not a network invariant.

### Learning Resources

- [Debian administrator handbook](https://www.debian.org/doc/manuals/debian-handbook/)
- [GNU Bash history](https://www.gnu.org/software/bash/manual/html_node/Bash-History-Facilities.html)
- [Linux man-pages](https://man7.org/linux/man-pages/)
- [Original peer audit](./audit/README.md)

---

**Navigation:** [↑ AdminSys projects](../INDEX.md) · [Track roadmap](../QUESTS.md) · [Curriculum map](../../README.md)
