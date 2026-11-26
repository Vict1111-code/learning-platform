# Obfuscator

### Objective

The goal of this project is to understand polymorphic encryption. Principle used by computer virus developers to change the signature of their programs.

### Guidelines

You need to develop a program that self-modifies on form, but that will keep these same features, a simple SSH reverse shell. You have the choice of architecture, operating system and language.

### Advice

https://en.wikipedia.org/wiki/Netcat  
https://www.vx-underground.org/  
http://z0mbie.daemonlab.org/pgames.txt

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

Understanding of how executables are laid out and loaded, process basics, and enough systems programming to read and write binaries. Read [`merge`](../merge/README.md) for executable-format background.

### Skills, Tech Stack & Concepts

**Polymorphism and code signatures** at a conceptual level: why antivirus engines use static signatures, and how self-modifying or re-encoded code changes its on-disk signature while keeping behaviour. The exercise's payload is a simple SSH reverse shell, chosen so the *mechanism* (changing form across runs) is what you study.

### Lab setup & safety

Build and run only inside an **isolated VM** with no bridge to networks or machines you do not own. The reverse shell must connect only between hosts you control in that lab. Nothing here is to be deployed anywhere real.

### Suggested learning milestones

1. Describe, in your README, how signature-based detection works and why a changing signature defeats it.
2. Produce a program whose on-disk bytes differ between runs while its function is unchanged.
3. Demonstrate the benign reverse shell between two lab hosts you own.
4. Explain how a defender would still detect the behaviour (heuristics, network egress, EDR).

### Detection & mitigation (defender's view)

The real takeaway is detection despite obfuscation: behavioural/heuristic analysis, network egress monitoring, and endpoint detection and response (EDR) catch what static signatures miss. State this explicitly in your write-up.

### Independent checklist

- [ ] The README explains polymorphism and how the signature changes each run.
- [ ] All testing happened in an isolated VM between owned hosts.
- [ ] Mitigation/detection recommendations are included.

### Ethics & legal

Only ever act on systems, samples and data you own or are explicitly authorized to test, inside the isolated lab this project describes. The techniques here can be illegal and harmful if used elsewhere; the audit's own ethics section is part of the grade. When reporting a real issue, follow coordinated/responsible disclosure.

### Learning Resources

- [Netcat — Wikipedia](https://en.wikipedia.org/wiki/Netcat)
- [Polymorphic code — Wikipedia](https://en.wikipedia.org/wiki/Polymorphic_code)
- [Antivirus software — detection techniques](https://en.wikipedia.org/wiki/Antivirus_software)
- [Original statement](./README.md) and [original audit](./audit/README.md)

---

**Navigation:** [↑ Cybersecurity projects](../INDEX.md) · [Curriculum map](../../README.md)
