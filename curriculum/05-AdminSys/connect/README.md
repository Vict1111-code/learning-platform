## connect

To communicate over a network, a computer must have an IP address.

The computer can choose its own IP address (static) or can ask a DHCP server to assign one (dynamic).

Generally, clients (smartphones, laptops, etc...) rely on DHCP servers to have a dynamic IP address and servers have a static IP address.

For this project you will need to add these 3 VM :

### For VirtualBox 

- [01_connect_box](https://assets.01-edu.org/sys/01_connect_box.tar.gz)
- [01_connect_machine1](https://assets.01-edu.org/sys/01_connect_machine1.tar.gz)
- [01_connect_machine2](https://assets.01-edu.org/sys/01_connect_machine2.tar.gz)

### For UTM

- [01_connect_box](https://assets.01-edu.org/sys/01_connect_box.utm.zip)
- [01_connect_machine1](https://assets.01-edu.org/sys/01_connect_machine1.utm.zip)
- [01_connect_machine2](https://assets.01-edu.org/sys/01_connect_machine2.utm.zip)

The VM are configured like this :

```
        N E T W O R K S                C O M P U T E R S
_______________________________     ________________________

.-----------------------------.
|          Internet           |
'-----------------------------'
               ^
               |
               v
.-----------------------------.
|              NAT            |
|                             |
|         DHCP server         |     .----------------------.
|          DNS server         |     |         box          |
|                             |     |                      |
|              (10.0.2.2) NIC |<--->|  INT_2 (10.0.2.15)   |
|                             |     |   ^                  |
'-----------------------------'     |   |                  |
.-----------------------------.     |   |                  |
|      Internal Network       |     |   | DHCP server      |
|                             |     |   v                  |
|                           |<----->|  INT_1 (192.168.0.1) |
|                           | |     |                      |
|                           | |     '----------------------'
|                           | |     .----------------------.
|                           | |     |       machine1       |
|                           | |     |                      |
|                           |<----->|  INT_1 (192.168.0.2) |
|                           | |     |                      |
|                           | |     '----------------------'
|                           | |     .----------------------.
|                           | |     |       machine2       |
|                           | |     |                      |
|                           |<----->|  INT_1 (192.168.0.2) |
|                             |     |                      |
'-----------------------------'     '----------------------'
```

You will only have control over "machine2". This computer have Internet access through the "box".

Machine Credentials: Use 'root' as the login and a single space (' ') as the password.

Configure the network of the connect_box to use the NAT network, following the diagram provided above.

Start the 3 VM and test on machine2 the connectivity quality with this command :

```
timeout --signal SIGINT 1m ping google.com
```

After one minute the result shows the percentage of lost packets. It should be quite high (above 10%).
machine1 and machine2 have the same IP address, which leads to connectivity problems.

Find how to :

- change the IP address to avoid the conflict
- make the IP address dynamic (attributed by the box DHCP server)

---

## Reconstruction learning guide

> Editorial supplement: the original 01edu instructions above and [canonical peer audit](./audit/README.md) remain unchanged. This guide provides safe learning/testing context, not an official solution or replacement grading criteria.

### Prerequisites

[Add VM](../add-vm/README.md), console administration from [Login](../login/README.md), IPv4 addressing, subnet masks, DNS, DHCP, NAT and isolation between virtual network adapters.

### Skills, Tech Stack & Concepts

- **Lab topology:** Three **provided** VMs—`01_connect_box`, `01_connect_machine1`, `01_connect_machine2`—with a router/DHCP server and an internal virtual network.
- **Core task:** Diagnose two machines assigned the same `192.168.0.2` address; using **machine2 only**, configure a nonconflicting static address then a dynamic address obtained via the box's DHCP server.
- **Evidence:** Run the source's one-minute, bounded ping and demonstrate packet loss close to 0% after each correction.

### Suggested implementation milestones

1. Import the three platform-appropriate VM images and record a snapshot; keep the lab private to the virtualization environment.
2. Inspect the documented virtual NAT/internal adapter assignments and confirm the gateway and DHCP roles.
3. Measure the original duplicate-IP problem from machine2 using the bounded diagnostic ping; record packet loss, route and address information.
4. Set a unique machine2 address in the intended subnet, ensure an appropriate default route/DNS and retest Internet connectivity.
5. Switch machine2 to DHCP using the lab box, renew its lease, inspect the assigned address and retest. Present both outcomes for the [official audit](./audit/README.md).

### Independent test matrix

- [ ] Three expected VM names are present, attached to the correct lab networks.
- [ ] The original duplicated address is diagnosed without modifying the protected machine1 guest.
- [ ] A unique static machine2 address restores connectivity and yields near-zero loss in the auditor's one-minute test.
- [ ] DHCP can obtain a valid nonconflicting address from the intended lab server; ping remains near-zero loss.
- [ ] DNS, routing, virtual adapters and guest reboot/persistence are checked separately.

### Source and dependency caveats

Do **not** reconfigure the user's real host network or third-party machines to reproduce this exercise. The initial diagram intentionally assigns machine1 and machine2 the same IP address to create the fault. Packet-loss measurements depend on network conditions and DNS; the auditable requirement is to eliminate the lab's address collision, not guarantee a universal 0% Internet packet loss. The original default root/space credential must stay inside the isolated training VMs.

### Learning Resources

- [Debian network configuration](https://wiki.debian.org/NetworkConfiguration)
- [DHCP overview](https://www.rfc-editor.org/rfc/rfc2131)
- [IPv4 addressing](https://www.rfc-editor.org/rfc/rfc791)
- [Original peer audit](./audit/README.md)

---

**Navigation:** [↑ AdminSys projects](../INDEX.md) · [Track roadmap](../QUESTS.md) · [Curriculum map](../../README.md)
