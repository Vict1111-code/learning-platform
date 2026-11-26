## remote

### Connect

To type commands in a distant shell, you can use your peripherals (keyboard, monitor) or [SSH](<https://en.wikipedia.org/wiki/SSH_(Secure_Shell)>).

It is more comfortable to use SSH because you can use your usual terminal, with the right keymap, theme, etc.

To do this exercise you will need to add this VM :

### For VirtualBox 

- [01_remote](https://assets.01-edu.org/sys/01_remote.tar.gz)

### For UTM

- [01_remote](https://assets.01-edu.org/sys/01_remote.utm.zip)

Because the VM is behind the virtualization software router you can't access it directly. Unless you add a port forwarding rule in the VM settings that maps a host port to a guest port. Host refers to your machine and guest to the VM.

Host & guest IP addresses don't need to be specified, guest port needs to be 22 because that's SSH default listening port.

Then connect to it via SSH (this is the only way since consoles are disabled) :

```
ssh -p HOST_PORT root@localhost
```

### Configure

It is recommended to change the default SSH port (22) to prevent bots from trying to connect to it.

Since we are pretending that the guest VM is a server, change the SSH service port and make sure the port forwarding still works !

In addition, you will need to allow the new port in the firewall `ufw`.

---

## Reconstruction learning guide

> Editorial supplement: the original 01edu instructions above and [canonical peer audit](./audit/README.md) remain unchanged. This guide provides safe learning/testing context, not an official solution or replacement grading criteria.

### Prerequisites

[Add VM](../add-vm/README.md), TCP/IP networking from [Connect](../connect/README.md), a hypervisor capable of NAT port forwarding and familiarity with command-line SSH.

### Skills, Tech Stack & Concepts

- **VM networking:** Port forwarding between host and guest, localhost service access, distinction between guest SSH listener and host forwarding port.
- **Server administration:** SSH connection, service reconfiguration, firewall `ufw` rules and verification of both listener and forwarding after changing the guest port.
- **Source task:** Import `01_remote`, connect over SSH (console is disabled), change the guest SSH port and restore working host-to-guest forwarding.

### Suggested implementation milestones

1. Import the platform-specific `01_remote` lab VM and keep it on a dedicated NAT lab network; take a snapshot.
2. Add a host-local port-forward rule to guest port 22. Connect using `ssh -p HOST_PORT root@localhost` and confirm the guest identity.
3. Select a new guest SSH port and update server settings in the isolated lab. **Permit the new port in `ufw` before changing the SSH listener** to avoid losing access.
4. Update host→guest forwarding to the guest's new listener port, confirm the SSH service is active and reconnect from the host.
5. Show both the hypervisor forwarding rule and an authenticated SSH session satisfying the [original audit](./audit/README.md).

### Independent test matrix

- [ ] Imported VM exists and guest SSH is reachable through localhost forwarding, without direct exposure to other hosts.
- [ ] Initial host-to-guest forwarding targets port 22 and works over SSH.
- [ ] Guest SSH listener, `ufw` rule and NAT forwarding all agree on the new port.
- [ ] A subsequent host SSH connection succeeds on the updated host port.
- [ ] Unauthorized or failed reconnection does not require disabling the firewall or exposing a public SSH service.

### Source and dependency caveats

The original recommends changing port 22 to discourage bots. **Port changes are not a substitute for strong authentication, key-based access controls, updates and appropriate firewall restrictions.** The source asks for root SSH in its training VM; do not generalize that to an Internet-facing server. Only modify the provided VM and its localhost port-forward rule.

### Learning Resources

- [OpenSSH manual](https://www.openssh.com/manual.html)
- [Ubuntu UFW introduction](https://ubuntu.com/server/docs/firewalls)
- [VirtualBox NAT port forwarding](https://www.virtualbox.org/manual/ch06.html)
- [Original peer audit](./audit/README.md)

---

**Navigation:** [↑ AdminSys projects](../INDEX.md) · [Track roadmap](../QUESTS.md) · [Curriculum map](../../README.md)
