# AdminSys — Source-Based Prerequisite Matrix

> **Evidence status:** Six current source-confirmed subjects and their audits. This describes instructional preparation, **not authoritative Galaxy unlock metadata**.

| Subject | Prerequisites and environment | Evidence tier |
| --- | --- | --- |
| [Linux](./linux/README.md) | Virtualization support, Debian installer image, architecture-appropriate hypervisor | Entry foundation |
| [Login](./login/README.md) | [Linux](./linux/README.md): previously installed, bootable Debian system | **Source-described prior installation** |
| [Add VM](./add-vm/README.md) | Hypervisor handling from [Linux](./linux/README.md); official `01_add-vm` VM archive | Technical and source-provided lab image |
| [Connect](./connect/README.md) | [Add VM](./add-vm/README.md) import/snapshot workflow, IP/DHCP/NAT familiarity | Editorial preparation, not a source-required `01_add-vm` guest |
| [Remote](./remote/README.md) | Imported `01_remote` lab VM, SSH, NAT port forwarding, firewall configuration; [Connect](./connect/README.md) helpful | Original requires its **own** VM; preceding network skills recommended |
| [Scan](./scan/README.md) | Two course-supplied lab VMs, SSH forwarding, ARP/IP/TCP knowledge; [Remote](./remote/README.md) helpful | Explicit supplied two-VM scope and an SSH entry path; prior Remote project not named as mandatory |

## Requirements, risks and source caveats

**Architecture split:** The source prescribes x86-64 VirtualBox archives or Apple Silicon UTM images for most supplied guests. VM archive names/paths must be verified per platform.

**Historical training credentials:** Login's source-fixed password and the supplied guest root password are intentionally weak. Use only inside disposable isolated VM networks and never for the host or public servers.

**IP conflict:** Connect's diagram assigns machine1 and machine2 the same `192.168.0.2` on purpose. The learner's permitted intervention is to reconfigure machine2, first statically and then by DHCP. The expected close-to-zero packet loss in the audit is a local evaluation goal, not a universal Internet SLA.

**SSH security:** The Remote source's SSH port change deters default-port background noise but does not replace authentication, least privilege, patching and firewall controls.

**Authorized network scanning:** Scan's exercises are permitted against the two provided VMs only; no third-party scanning is implied.

The older count of **17** needs an authoritative node-name/Galaxy reconciliation. Do not make extra directories or merge to `master` without verification and authorization.
