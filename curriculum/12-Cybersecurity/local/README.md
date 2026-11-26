## Local

### Guideline

In this project you will learn about Privilege escalation We will provide a VM 01-Local1.ova.
You have to install it locally in VirtualBox And then found a way to go inside it and get root access.
There will be no visible IP address, you must find a way to get it.
You have to become root and get the flag.

- [01-Local1.ova](https://assets.01-edu.org/cybersecurity/local/01-Local.ova). For machine running with Apple Silicon CPU or ARM architecture (e.g. M1, M2 ...) use the following [01-Local1.utm.zip](https://assets.01-edu.org/cybersecurity/local/01-Local1.utm.zip)
  SHA1 for `01-Local1.ova`: f3422f3364fd38e8183740f8f57fa951d3f6e0bf
  SHA1 for `01-Local1.utm.zip`: d4a40ca50044778ddc01a57ac16382e4140000e0

- The modification in GRUB or in the VM to get the root access is forbidden!

### Advice

Read about [privilege escalation](https://en.wikipedia.org/wiki/Privilege_escalation).

### Submission and audit

- Virtual box must be installed in your machine for the audit!

Files that must be inside your repository:

- A README.md file, Which explains all the steps you went through in order to reach root access.

Don’t hesitate to double-check the names of your folders and files to ensure they are correct!

> ⚠️ These methods and tools are for educational purposes only, so that you have a better understanding of how to protect against similar vulnerabilities. You must ensure that you do not attempt any exploit-type activity without the explicit permission of the owner of the machine, system or application. Failure to obtain permission risks breaking the law.

---

## Reconstruction learning guide

> Editorial teaching supplement only; the exact original 01edu statement above and [canonical audit](./audit/README.md) are preserved and retain assessment authority. This guide is defensive and for **authorized, isolated lab use only** — it adds concepts, safe-lab setup, detection and mitigation, and ethics context, not new offensive steps.

### Prerequisites

Linux fundamentals, VirtualBox/UTM, basic networking, and comfort reading system configuration. Pairs with [`escalator`](../escalator/README.md).

### Skills, Tech Stack & Concepts

**Privilege escalation concepts on Linux**: how a low-privilege user can reach root through misconfigurations (SUID binaries, sudo rules, weak file permissions, cron). The learning goal is to recognise and fix these as a system hardener.

### Lab setup & safety

Use **only** the course-supplied `01-Local1` VM, verified by the published SHA1. Modifying GRUB or the VM to shortcut root is forbidden by the statement. Do not apply any technique outside this provided VM.

### Suggested learning milestones

1. Import and verify the VM by its SHA1 checksum; snapshot before starting.
2. Find the VM's IP on your isolated host-only network.
3. Enumerate the system methodically and document what you find.
4. Reach root within the VM's intended path, read the flag, then write the remediation: how to fix each misconfiguration you used.

### Detection & mitigation (defender's view)

The deliverable the audit cares about is remediation. For every weakness, state the fix (remove SUID, tighten sudoers, correct permissions) — that is the hardening skill.

### Independent checklist

- [ ] VM SHA1 matches the published value.
- [ ] All work stayed inside the provided VM on an isolated network.
- [ ] The README documents each step and a concrete fix for each weakness.

### Ethics & legal

Only ever act on systems, samples and data you own or are explicitly authorized to test, inside the isolated lab this project describes. The techniques here can be illegal and harmful if used elsewhere; the audit's own ethics section is part of the grade. When reporting a real issue, follow coordinated/responsible disclosure.

### Learning Resources

- [Privilege escalation — Wikipedia](https://en.wikipedia.org/wiki/Privilege_escalation)
- [Linux SUID/SGID permissions — man page](https://man7.org/linux/man-pages/man1/chmod.1.html)
- [sudo security — sudoers manual](https://www.sudo.ws/docs/man/sudoers.man/)
- [Original statement](./README.md) and [original audit](./audit/README.md)

---

**Navigation:** [↑ Cybersecurity projects](../INDEX.md) · [Curriculum map](../../README.md)
