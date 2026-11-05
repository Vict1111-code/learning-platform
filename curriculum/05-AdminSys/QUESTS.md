# AdminSys — Progressive Linux and System Administration Path

> **Status:** Evidence-based editorial ordering of **six locally source-confirmed projects**, not a certified Galaxy unlock sequence. The historical planning count of **17** must be reconciled against named authoritative Galaxy nodes; do not invent 11 absent local subjects.

## Entry requirements

A computer with supported virtualization, disk/RAM for Debian and the provided virtual machines, baseline terminal familiarity, and a commitment to working **only on disposable, authorized lab VMs**. Host architecture dictates the provided hypervisor/image choice (VirtualBox for x86-64; UTM for Apple Silicon in the source).

## Quest 01 — Linux and accounts

1. [Linux](./linux/README.md) — create and boot Debian in a VM, log into the guest console and shut it down cleanly. The original [audit](./linux/audit/README.md) requires a boot of less than two minutes.
2. [Login](./login/README.md) — practice standard/root console sessions, passwords, shell history, virtual consoles, UIDs, PIDs and inodes, as assessed by [the audit](./login/audit/README.md).

## Quest 02 — Reproducible virtual machines

3. [Add VM](./add-vm/README.md) — import the official architecture-specific `01_add-vm` guest, take a snapshot, boot and shut down. See [the audit](./add-vm/audit/README.md).

## Quest 03 — Networking and remote access

4. [Connect](./connect/README.md) — import three provided VMs, correct machine2's duplicate-IP conflict, then configure DHCP and test packet loss. See [the audit](./connect/audit/README.md).
5. [Remote](./remote/README.md) — use localhost NAT port forwarding to SSH into the supplied guest, change the listener port, update `ufw` and reconnect. See [the audit](./remote/audit/README.md).

## Quest 04 — Authorized network discovery lab

6. [Scan](./scan/README.md) — use only the two original isolated VMs, examine ARP/IP/TCP discovery in a bounded authorized network, and demonstrate the original success prompt from the learner VM to [the auditor](./scan/audit/README.md).

## Prerequisite and security rules

- The source explicitly assumes a previously installed Debian guest in Login and provided images for Add VM, Connect, Remote and Scan. It **does not** explicitly state that completion of Connect is a hard unlock for Remote or that Remote is a Galaxy prerequisite for Scan. These are skill-based recommendations.
- Keep the low-security training passwords (**the original Login exercise's fixed password and the supplied VM's single-space root password**) confined to isolated disposable guests. They are not acceptable production credentials.
- Protect the user's real host and third-party networks. Only scan and administer supplied, owned or explicitly authorized lab systems. Do not publish login secrets or bridge vulnerable course images into sensitive real networks.
- The original VM downloads can be large, and the course's images/assets are distinct from the four locally stored illustrations. A complete external VM archive verification is still outstanding.

See [PREREQUISITES.md](./PREREQUISITES.md) for evidence tiers and [VALIDATION.md](./VALIDATION.md) for source preservation and acceptance status.

## Completion checklist

- [x] Identify six actual source-backed AdminSys subject and audit folders.
- [x] Match the 12 canonical README/audit Git hashes against `01-edu/public@master`.
- [x] Provide individualized six-part editorial guides without altering original source instructions.
- [ ] Execute CI source/structure/asset gates and verify run conclusion.
- [ ] Audit external hypervisor, documentation and course-VM archives, including availability, size and content relevance.
- [ ] Reconcile the old planning count of **17** and the quest order against authoritative Galaxy nodes.
