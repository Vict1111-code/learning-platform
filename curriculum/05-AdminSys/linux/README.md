## Linux

### Introduction

Linux is the most widely used kernel (the core of an operating system).

Linux can be found everywhere there is a computer : data centers, phones, gaming consoles, cars, planes, submarines, space stations...

Operating systems using the Linux kernel are called "Linux distributions".

![Tux mascot](tux.png)

> "But this wasn't to be just any penguin. Above all, Linus wanted one that looked happy, as if it had just polished off a pitcher of beer and then had the best sex of its life."
>
> _Just for Fun: The Story of an Accidental Revolutionary_ (Linus Torvalds, David Diamond)

---

This series of projects will introduce you to a Linux distribution called Debian and its use in servers (always-on computers providing the required services for Internet and applications).

You'll become a better programmer by knowing what's underneath your programs and what's behind Cloud services.

It will also allow you to learn some tricks to better control your machine and servers.

### Virtualization

To practice in a standardized manner and without the risk of altering your own operating system, you should install a virtualization software that is compatible with your chip architecture.

For X86-64 chips, we recommend using [VirtualBox](https://www.virtualbox.org/wiki/Downloads). For Apple Silicon chips, we recommend using [UTM](https://mac.getutm.app/).

This allows you to run virtual machines - virtual computers accessible through a window. This way, you can run Linux, Windows, and macOS in separate windows at the same time, regardless of your operating system.

### Installation

### Installation

Operating systems are usually installed with a "disk image" that can be written to a USB stick or CD/DVD for installation on a computer, or kept as is for installation in a virtual machine (which is the case here).

Install Debian (ISO installer "netinst" is recommended) in a VM (Virtual Machine). The steps are :

- Create the VM.
- Start the VM and attach the ISO file as an optical drive (CD/DVD).
- Follow the steps of the installer, it will reboot with a Debian system ready to use.

### Shut down

close the VM using the command line after login in the console

---

## Reconstruction learning guide

> Editorial supplement: the original 01edu instructions above and [canonical peer audit](./audit/README.md) remain unchanged. This guide provides safe learning/testing context, not an official solution or replacement grading criteria.

### Prerequisites

Basic computer hardware/operating-system concepts, terminal use, enough storage for a Debian virtual machine, and virtualization support for your CPU. No previous AdminSys project is required.

### Skills, Tech Stack & Concepts

- **Required environment:** Debian Linux guest installed from an ISO inside a virtualization program. The original recommends VirtualBox for x86-64 and UTM for Apple Silicon; use hardware-compatible virtualization and a verified Debian ISO.
- **Concepts:** Linux kernel versus distribution, host/guest isolation, installer ISO, virtual disks, console login, shutdown, resource allocation and first-boot verification.
- **Assessment:** Working virtualization software, Debian boots within two minutes, and you can log in and shut down **from its console command line**.

### Suggested implementation milestones

1. Inspect host architecture and virtualization support; choose an appropriate hypervisor and obtain the Debian `netinst` ISO from its official distribution channel.
2. Create a VM with sufficient RAM and storage for Debian while avoiding changes to the host system; attach the ISO and install Debian.
3. Restart from the installed virtual disk, confirm a successful console login and inspect operating-system details.
4. Practice a graceful shutdown using a command in the guest console and restart to establish repeatability.
5. Demonstrate the original [peer audit](./audit/README.md): virtualization installed, Debian boot under two minutes, console login and terminal shutdown.

### Independent test matrix

- [ ] Virtualization software launches on the host without changing the host operating system.
- [ ] The VM boots into installed Debian from its virtual disk in under two minutes on audit hardware.
- [ ] Guest console login succeeds; the system shuts down gracefully from the command line.
- [ ] VM restart succeeds after shutdown; setup evidence is reproducible.

### Source and dependency caveats

The original contains **two consecutive “Installation” headings**; preserve both instead of altering the official statement. The source describes running multiple operating systems in VMs, but the actual audit requires **one Debian VM**. Verify CPU architecture before choosing installer images. Do not paste downloaded scripts into a privileged host shell.

### Learning Resources

- [Debian installation guide](https://www.debian.org/releases/stable/installmanual)
- [Debian installer downloads](https://www.debian.org/distrib/netinst)
- [VirtualBox manual](https://www.virtualbox.org/manual/)
- [UTM documentation](https://docs.getutm.app/)
- [Original peer audit](./audit/README.md)

---

**Navigation:** [↑ AdminSys projects](../INDEX.md) · [Track roadmap](../QUESTS.md) · [Curriculum map](../../README.md)
