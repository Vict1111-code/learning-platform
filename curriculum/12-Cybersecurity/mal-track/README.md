# Mal Track

"Even the lion has to defend himself against flies"

### Objective

The goal of this project is to understand the basic operation of a computer virus on a Windows environment and simple methods to eradicate them.

### Guidelines

The purpose of this project is to create a program that will kill the [malware](<./resources/mal-track(Fynloski%20sample%2C%20ON%20VM%20ONLY).zip>), remove its execution from the startup of the machine, stops and removes it from the virtual machine and display the ip address of the attacker.

This project is carried out on a virtual machine (in your malware analysis lab).
You are free to choose your virtual machine, it must be windows-based. (but in the audit you will use an official windows virtual machine!)
You are free to choose the programming language for your program.

### Advice

https://www.microsoft.com/en-us/wdsi/threats/malware-encyclopedia-description?Name=Win32%2fFynloski

### Submission and audit

Files that must be inside your repository:

- Your program source code.
- a README.md file, Which clearly explains how to use the program.

- Don’t hesitate to double check the names of your folders and files to ensure they are correct!

> ⚠️ These methods and tools are for educational purposes only, so that you have a better understanding of how to protect against similar vulnerabilities. You must ensure that you do not attempt any exploit-type activity without the explicit permission of the owner of the machine, system or application. Failure to obtain permission risks breaking the law.

---

## Reconstruction learning guide

> Editorial teaching supplement only; the exact original 01edu statement above and [canonical audit](./audit/README.md) are preserved and retain assessment authority. This guide is defensive and for **authorized, isolated lab use only** — it adds concepts, safe-lab setup, detection and mitigation, and ethics context, not new offensive steps.

### Prerequisites

Windows process/registry/startup model, a compiled or scripting language, and an isolated Windows analysis VM. The live sample is **not stored in this repo**.

### Skills, Tech Stack & Concepts

**Malware eradication and persistence analysis**: enumerating processes, finding and removing persistence (Run/RunOnce registry keys, startup folders), terminating a malicious process, and extracting indicators such as a callback IP. This is incident-response tooling.

### Lab setup & safety

The Fynloski sample is a **live virus** and is deliberately absent from this repository. Obtain it only from the official subject and only inside a disposable, network-isolated Windows VM. Never place it on a real machine or shared storage.

### Suggested learning milestones

1. Describe how Windows startup/persistence works (Run/RunOnce keys, startup folder, services).
2. In the lab VM, build a tool that kills the malware process and removes its persistence entries.
3. Extract and display the attacker/callback IP as the audit expects.
4. Recommend preventive controls (application allow-listing, least privilege, EDR).

### Detection & mitigation (defender's view)

This *is* the defensive project: you are writing a cleaner. Tie each step to a standard incident-response phase (identify, contain, eradicate, recover) and name the IOCs you used.

### Independent checklist

- [ ] The sample was handled only in an isolated VM and never committed.
- [ ] The tool kills the process and clears all four documented registry locations.
- [ ] The attacker IP is recovered and the report maps steps to IR phases.

### Ethics & legal

Only ever act on systems, samples and data you own or are explicitly authorized to test, inside the isolated lab this project describes. The techniques here can be illegal and harmful if used elsewhere; the audit's own ethics section is part of the grade. When reporting a real issue, follow coordinated/responsible disclosure.

### Learning Resources

- [Microsoft — Win32/Fynloski description](https://www.microsoft.com/en-us/wdsi/threats/malware-encyclopedia-description?Name=Win32%2fFynloski)
- [Sysinternals Process Monitor](https://learn.microsoft.com/en-us/sysinternals/downloads/procmon)
- [Autoruns for Windows (persistence inspection)](https://learn.microsoft.com/en-us/sysinternals/downloads/autoruns)
- [Original statement](./README.md) and [original audit](./audit/README.md)

---

**Navigation:** [↑ Cybersecurity projects](../INDEX.md) · [Curriculum map](../../README.md)
