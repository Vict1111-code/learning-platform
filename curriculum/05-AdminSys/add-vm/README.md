## add-vm

### Add a virtual machine

We provide virtual machines for both, X86-64 chips and Apple Silicon chips bases systems, you need to download & add to your virtualization software.

For X86-64 chips, you have to use [VirtualBox](https://www.virtualbox.org/wiki/Downloads).

For Apple Silicon chips, you have to use [UTM](https://mac.getutm.app/).

Each VM will contain a system in a certain state that you will need to use in order to crack the sysadmin exercises. Their names start with "01_" in order to avoid conflict with your VM names.

You can download these VM here :

https://assets.01-edu.org/sys

### VirtualBox instructions:

For this exercise you need to download the archive : [01_add-vm.tar.gz](https://assets.01-edu.org/sys/01_add-vm.tar.gz).

Extract it in the folder `VirtualBox VMs` which is located in your [home directory](https://en.wikipedia.org/wiki/Home_directory).

In VirtualBox :

- Select on the menu bar : <u>M</u>achine → <u>A</u>dd
- Open the file `01_add-vm.vbox`

The VM should appear on the list under the name "01_add-vm".

### UTM instructions:

For this exercise you need to download the archive : [01_add-vm.utm.zip](https://assets.01-edu.org/sys/01_add_vm.utm.zip).

Create UTM_VMs folder in your Desktop and extract **01_add-vm.utm** to it

In UTM:

- Select on the menu bar : Files→ open
- Navigate to`01_add-vm.utm` and select it

The VM should appear on the list under the name "01_add-vm".

(Note: the **.utm** are not files, they are directories.)

### Snapshots

A snapshot is a state of a system at a given time, just like a version or a copy.

Let's imagine that you want to modify a text or a drawing, that you make a copy before, keeping the original... This is a snapshot.

Software that makes extensive use of this feature :

- Git (a commit is a snapshot)
- Windows System Restore (a restore point is a snapshot)
- macOS Time Machine (each backup is a snapshot)
- Linux LVM (Logical Volume Manager)
- Filesystems : Btrfs, ZFS
- Hypervisors like the one you are currently using : VirtualBox or UTM

**We recommend that this be the first thing you do after importing a VM.**
This way you can break it, go in the wrong direction or want to try another way and at any time you can go back to the original state.

If you forgot to do so and want to make a fresh start, you can always delete the VM (all files) and add it again in VirtualBox.

### Check

Since all VMs are based on this one, check that it is working properly by starting and stopping it gracefully.

The username is `root` and the password is a single space.

---

## Reconstruction learning guide

> Editorial supplement: the original 01edu instructions above and [canonical peer audit](./audit/README.md) remain unchanged. This guide provides safe learning/testing context, not an official solution or replacement grading criteria.

### Prerequisites

[Linux](../linux/README.md) installation experience, basic hypervisor navigation, host and guest CPU architecture and enough disk space for a provided VM image.

### Skills, Tech Stack & Concepts

- **Hypervisors:** VirtualBox on x86-64; UTM on Apple Silicon as specified. Importing a prebuilt guest image and preserving its supplied state.
- **Snapshots:** Creating a safe rollback point before making changes; distinction between snapshots and independent backups.
- **Original deliverable:** Imported VM named `01_add-vm`, successful boot and graceful shutdown, with a snapshot demonstrated to an auditor.

### Suggested implementation milestones

1. Confirm architecture and fetch the corresponding official VirtualBox `.tar.gz` or UTM `.utm.zip` archive; inspect archive size and expected extracted filenames.
2. Import `01_add-vm` through the appropriate hypervisor, ensuring the host filesystem paths match the source instructions.
3. Before experimenting with guest settings, create and name a snapshot and verify that the snapshot appears in the hypervisor interface.
4. Start the imported VM, log into the isolated training guest using its source-provided credentials and shut it down gracefully.
5. Reproduce the [original audit](./audit/README.md) with a clean guest boot and visible snapshot.

### Independent test matrix

- [ ] Correct architecture-specific archive imported; guest is listed as exactly `01_add-vm`.
- [ ] A snapshot exists before modifications and can be identified in the hypervisor.
- [ ] VM boots, accepts its training account and shuts down without forced power-off.
- [ ] Snapshot and VM operations do not alter any production machine.

### Source and dependency caveats

The source ships a **root account whose password is a single space**. This is a historical training credential; run such guests only on an isolated lab network, never bridged directly to sensitive LANs or exposed to the Internet as remotely accessible servers. The UTM archive **display name** differs from its linked filename (`01_add-vm.utm.zip` versus `01_add_vm.utm.zip`); verify the actual archive before import. A VM snapshot is not a complete substitute for an independent backup.

### Learning Resources

- [VirtualBox documentation](https://www.virtualbox.org/manual/)
- [UTM documentation](https://docs.getutm.app/)
- [Debian virtualization reference](https://wiki.debian.org/Virtualization)
- [Original peer audit](./audit/README.md)

---

**Navigation:** [↑ AdminSys projects](../INDEX.md) · [Track roadmap](../QUESTS.md) · [Curriculum map](../../README.md)
