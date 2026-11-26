# Web Hack

### Objective

To validate the project you will have to deploy the [web platform](./resources/webhack.zip), find at least 3 vulnerabilities and develop a c99, r57 type shell. Your php shell should allow you to add a file, delete a file, and execute a command.

### Advice

https://owasp.org/  
https://en.wikipedia.org/wiki/Web_shell

### Submission and audit

Files that must be inside your repository:

- a README.md file, Which explains all the steps you went through in order to benefit from the all vulnerabilities and how to fix all of them.

Don’t hesitate to double check the names of your folders and files to ensure they are correct!

> ⚠️ These methods and tools are for educational purposes only, so that you have a better understanding of how to protect against similar vulnerabilities. You must ensure that you do not attempt any exploit-type activity without the explicit permission of the owner of the machine, system or application. Failure to obtain permission risks breaking the law.

---

## Reconstruction learning guide

> Editorial teaching supplement only; the exact original 01edu statement above and [canonical audit](./audit/README.md) are preserved and retain assessment authority. This guide is defensive and for **authorized, isolated lab use only** — it adds concepts, safe-lab setup, detection and mitigation, and ethics context, not new offensive steps.

### Prerequisites

HTTP, PHP basics, and how web servers handle file uploads and commands. A local, disposable deployment of the provided app.

### Skills, Tech Stack & Concepts

**Web application vulnerabilities (OWASP Top 10)** in a deliberately vulnerable PHP app, and what a 'web shell' is. The goal is to understand the vulnerability classes so you can fix them — the audit weights both exploitation *and* remediation.

### Lab setup & safety

Deploy the bundled [`webhack.zip`](./resources/webhack.zip) (DVWA, a deliberately vulnerable training app) **only** on an isolated local VM, never exposed to the internet. Test only this app on `localhost`.

### Suggested learning milestones

1. Deploy the training app locally and set its security level appropriately.
2. Identify at least three distinct vulnerability classes and explain each.
3. Study how a minimal PHP web shell works conceptually and why upload/exec paths are dangerous.
4. Write the fix for each vulnerability (input validation, parameterised queries, upload restrictions, least privilege).

### Detection & mitigation (defender's view)

The remediation half is the point: for every vulnerability, give the secure coding fix and a detection method (WAF rules, logging). Frame your write-up as a report to the app's developers.

### Independent checklist

- [ ] The app was deployed only on an isolated local environment.
- [ ] At least three vulnerabilities are explained with their fixes.
- [ ] The README covers both how each issue arises and how to prevent it.

### Ethics & legal

Only ever act on systems, samples and data you own or are explicitly authorized to test, inside the isolated lab this project describes. The techniques here can be illegal and harmful if used elsewhere; the audit's own ethics section is part of the grade. When reporting a real issue, follow coordinated/responsible disclosure.

### Learning Resources

- [OWASP Top Ten](https://owasp.org/www-project-top-ten/)
- [Web shell — Wikipedia](https://en.wikipedia.org/wiki/Web_shell)
- [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/)
- [Original statement](./README.md) and [original audit](./audit/README.md)

---

**Navigation:** [↑ Cybersecurity projects](../INDEX.md) · [Curriculum map](../../README.md)
