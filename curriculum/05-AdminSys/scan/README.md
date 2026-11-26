## scan

![scan1](scan1.png)

> You're going to do like Trinity in the movie _The Matrix Reloaded_. Except that you're not going to turn off the electricity in a city, and you probably don't wear as much leather, but that's okay.

---

By design and by default, most network entities have a high discoverability.

Whatever your motivations for exploring a network (hacking, curiosity...), you generally proceed in this order :

1. Scan a network to find hosts
2. Scan a host to get information (hardware, OS & exposed services)

`1.` can be done by analyzing the link layer of Internet protocols, in particular `ARP` in order to gather MAC addresses (the identifier of a network interface, such as Wi-Fi or Ethernet cards).

`2.` is usually performed by analyzing the network and transport layers, in particular the `IP` & `TCP` protocols with the `nmap` tool.

For the context, when you open a website, here are the protocols involved, from the highest to lowest level (the protocols at the top depend on those at the bottom):

- `HTTP`: application layer (website data) - messages
- `TLS`: application layer ("lock" sign) - secure connection
- `TCP`: transport layer (port number) - reliable connection
- `IP`: network layer (IP address) - global communication
- `ARP`: link layer (MAC address) - local communication

For this challenge, you will focus on `IP`, `ARP` & `TCP`, and therefore on IP/MAC addresses and ports.

You will need to add these 2 VMs:

### For VirtualBox

- [01_scan_RRF-CONTROL](https://assets.01-edu.org/sys/01_scan_RRF-CONTROL.tar.gz)
- [01_scan_laptop](https://assets.01-edu.org/sys/01_scan_laptop.tar.gz)

### For UTM

- [01_scan_RRF-CONTROL](https://assets.01-edu.org/sys/01_scan_RRF-CONTROL.utm.zip)
- [01_scan_laptop](https://assets.01-edu.org/sys/01_scan_laptop.utm.zip)

To perform your tasks you only need to use the two VMs.

You will only have control over "01_scan_laptop". A port forwarding is set on 10122 so you can connect through SSH, the password is a single space.

Your mission, should you choose to accept it, is to scan the network interface (`enp0s8` for VirtualBox,  `enp0s1` for UTM) and find a way in the server "01_scan_RRF-CONTROL", you will know you have succeeded when you see :

```
RRF-CONTROL> █
```

Because the virtualized Network is very slow (10 Mbps, Ethernet is usually 1000 Mbps), expect long scan times :

- ARP scanning takes up to 5 minutes
- port scanning takes up to half an one hour with the option `-T4` (even more without).

May the Fourth be with you.

---

---

![scan2](scan2.png)

> Another depiction of the `nmap` tool: in _Ocean's 8_, Rihanna uses [Kali Linux](https://www.kali.org) to steal a valuable diamond.
>
> Same strategy, different styles

---

## Reconstruction learning guide

> Editorial supplement: the original 01edu instructions above and [canonical peer audit](./audit/README.md) remain unchanged. This guide provides safe learning/testing context, not an official solution or replacement grading criteria.

### Prerequisites

[Connect](../connect/README.md) for IP/network diagnosis, [Remote](../remote/README.md) for SSH/NAT concepts, and proficiency with Linux interfaces and permitted diagnostic tooling.

### Skills, Tech Stack & Concepts

- **Scope:** A **closed two-VM, course-supplied lab only**: `01_scan_laptop` and `01_scan_RRF-CONTROL`. Access the laptop over the already configured localhost SSH forwarding on host port 10122.
- **Networking:** ARP and MAC discovery, TCP/IP services, service enumeration, interface selection and careful interpretation of network scan output.
- **Assessment:** Determine the reachable course-lab control host and achieve the prescribed `RRF-CONTROL>` terminal prompt **from the learner's lab laptop VM**.
- **Ethics:** Discover and inspect **only systems you own or are explicitly authorized to test**. This exercise does not authorize scanning live public infrastructure.

### Suggested implementation milestones

1. Import the two original lab VMs using matching CPU/virtualizer formats. Snapshot both and isolate their network from external hosts.
2. Verify host-port 10122 forwarding to the laptop's SSH service, inspect the correct dedicated lab adapter (`enp0s8` VirtualBox or `enp0s1` UTM), and document the permitted lab subnet.
3. Use local Linux interface, ARP and TCP service-inspection concepts to map the authorized VM-to-VM communication path; limit timeouts and scan ranges to the course network.
4. Identify the specific service or authenticated lab interaction intended by the supplied environment and document reproducible access to the target course VM.
5. Present `RRF-CONTROL>` from the laptop VM to the [official peer audit](./audit/README.md), without publishing credentials or testing third-party devices.

### Independent test matrix

- [ ] The two supplied VM names are present and running within the lab-only virtual network.
- [ ] Learner SSH access to the laptop works through the configured host-local forwarding on port 10122.
- [ ] Correct dedicated lab interface is selected, without scanning any non-lab network.
- [ ] Learner can explain the distinctions among ARP/MAC discovery, IP connectivity and TCP service inspection.
- [ ] The prescribed `RRF-CONTROL>` prompt is obtained and shown from the laptop VM; course systems remain intact.
- [ ] Any scanning demonstrates bounded scope and non-disruptive timing as discussed in the original statement.

### Source and dependency caveats

The subject's VM-target scenario is an explicitly contained teaching lab, not an invitation to scan arbitrary external networks. Its slow-link timings are estimates, not guarantees. The source and audit capitalize the success prompt differently (`RRF-CONTROL>` versus `RRF-control`); the new guide refers to the literal prompt in the statement without modifying either original. Never bridge training VMs into networks you do not control or publish root passwords.

### Learning Resources

- [Linux ARP overview](https://man7.org/linux/man-pages/man8/arp.8.html)
- [Nmap reference](https://nmap.org/book/man.html)
- [TCP specification](https://www.rfc-editor.org/rfc/rfc9293)
- [Original peer audit](./audit/README.md)

---

**Navigation:** [↑ AdminSys projects](../INDEX.md) · [Track roadmap](../QUESTS.md) · [Curriculum map](../../README.md)
