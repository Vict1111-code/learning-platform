# Injector

### Introduction

In this project you will see the binary headers.

You will choose the operating system and the architecture, the goal of this project is to develop a binder that merges two programs into one.

### Guidelines

Your program will need to merge the target program to an other

### Advice

https://en.wikipedia.org/wiki/File_binder  
https://en.wikipedia.org/wiki/Entry_point  
https://en.wikipedia.org/wiki/Mach-O  
https://en.wikipedia.org/wiki/Executable_and_Linkable_Format  
https://en.wikipedia.org/wiki/Portable_Executable

### Usage

```
$>  bin
01

$>  injector bin helloworld

$>  bin
01
hello world
```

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

Executable file formats (ELF, PE, Mach-O), entry points, and binary file I/O in your language. Read [`merge`](../merge/README.md), which covers the same binder idea in more depth.

### Skills, Tech Stack & Concepts

**Binary structure and entry points**: how an OS locates the entry point, what headers describe, and how a 'binder' can combine two programs so both run. This is low-level file manipulation and a concrete way to learn executable layout.

### Lab setup & safety

Work on a Linux VM with binaries you compiled yourself (the trivial `bin`/`helloworld` examples). Do not bind or tamper with third-party or system executables.

### Suggested learning milestones

1. Read and print the header fields of a sample executable for the format you target.
2. Combine two owned binaries so running the output runs both, as the usage block shows.
3. Explain how execution flow is preserved across both programs.

### Detection & mitigation (defender's view)

Defensive framing: binary tampering is what code signing, integrity checks and secure boot exist to prevent. Note in your write-up how a defender detects a modified/bound executable.

### Independent checklist

- [ ] The binder merges two self-made binaries into one that runs both.
- [ ] The README explains the executable format and entry point used.
- [ ] Only owned binaries were used.

### Ethics & legal

Only ever act on systems, samples and data you own or are explicitly authorized to test, inside the isolated lab this project describes. The techniques here can be illegal and harmful if used elsewhere; the audit's own ethics section is part of the grade. When reporting a real issue, follow coordinated/responsible disclosure.

### Learning Resources

- [Executable and Linkable Format (ELF) — Wikipedia](https://en.wikipedia.org/wiki/Executable_and_Linkable_Format)
- [Entry point — Wikipedia](https://en.wikipedia.org/wiki/Entry_point)
- [Code signing — Wikipedia](https://en.wikipedia.org/wiki/Code_signing)
- [Original statement](./README.md) and [original audit](./audit/README.md)

---

**Navigation:** [↑ Cybersecurity projects](../INDEX.md) · [Curriculum map](../../README.md)
