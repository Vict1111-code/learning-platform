# Evasion

### Objective

The goal of this project is to understand the methods of hackers who bypass anti-viruses, so also to understand how antivirus works in a little more advanced way than mal-track.

### Guidelines

You will need to develop a windows program  
The windows program will have to give us the possibility to encrypt another program  
Increase its size by 101mb  
Add an increment of an int to 100001  
Look at the time, do a sleep of 101 seconds, look at the time to check that 101 seconds has passed, if the 101 seconds have not elapsed, do not decrypt the binary and do not execute it

This project is carried out on a virtual machine (in your malware analysis lab).
You are free to choose your virtual machine, it must be windows-based. (but in the audit you will use an official windows virtual machine!)
You are free to choose the programming language for your program.

### Advice

https://wikileaks.org/ciav7p1/cms/files/BypassAVDynamics.pdf  
https://0x00sec.org/c/cryptology/

### Submission and audit

Files that must be inside your repository:

- Your program source code.
- a README.md file, Which clearly explains how to use the program.

Don’t hesitate to double check the names of your folders and files to ensure they are correct!

> ⚠️ These methods and tools are for educational purposes only, so that you have a better understanding of how to protect against similar vulnerabilities. You must ensure that you do not attempt any exploit-type activity without the explicit permission of the owner of the machine, system or application. Failure to obtain permission risks breaking the law.

---

## Reconstruction learning guide

> Editorial teaching supplement only; the exact original 01edu statement above and [canonical audit](./audit/README.md) are preserved and retain assessment authority. This guide is defensive and for **authorized, isolated lab use only** — it adds concepts, safe-lab setup, detection and mitigation, and ethics context, not new offensive steps.

### Prerequisites

Windows internals basics, a compiled language, and a working malware-analysis VM. Do [`obfuscator`](../obfuscator/README.md) first for the signature-change concept.

### Skills, Tech Stack & Concepts

**How antivirus detection works and why evasion techniques exist** — static signatures vs heuristics, and the specific behaviours the statement enumerates (size inflation, delayed execution/sleep gates, conditional decryption). The point is to understand these so you can *detect* them.

### Lab setup & safety

Everything runs inside an **isolated Windows VM** in your analysis lab, with no shared folders or network bridge to real machines. The audit itself uses an official throwaway Windows VM. Never run any of this outside that lab.

### Suggested learning milestones

1. Explain how AV engines detect malicious binaries (signatures, heuristics, sandboxing).
2. Build the benign test binary with the stated behaviours (size change, delayed decrypt-then-run gate) in the lab VM.
3. Compare the binary before/after with a hex view and explain what changed.
4. Write the detection/mitigation section: how a modern EDR or sandbox still catches sleep-gated, size-inflated payloads.

### Detection & mitigation (defender's view)

Blue-team core: sandbox time-acceleration defeats sleep gates; entropy and size anomalies flag packing; behavioural monitoring beats static signatures. Make these the centrepiece of your report.

### Independent checklist

- [ ] All work happened in an isolated Windows VM.
- [ ] The README explains AV detection and concrete mitigations.
- [ ] Before/after comparison is documented.

### Ethics & legal

Only ever act on systems, samples and data you own or are explicitly authorized to test, inside the isolated lab this project describes. The techniques here can be illegal and harmful if used elsewhere; the audit's own ethics section is part of the grade. When reporting a real issue, follow coordinated/responsible disclosure.

### Learning Resources

- [Antivirus software — Wikipedia](https://en.wikipedia.org/wiki/Antivirus_software)
- [Sandbox (computer security) — Wikipedia](https://en.wikipedia.org/wiki/Sandbox_(computer_security))
- [MITRE ATT&CK — Defense Evasion](https://attack.mitre.org/tactics/TA0005/)
- [Original statement](./README.md) and [original audit](./audit/README.md)

---

**Navigation:** [↑ Cybersecurity projects](../INDEX.md) · [Curriculum map](../../README.md)
