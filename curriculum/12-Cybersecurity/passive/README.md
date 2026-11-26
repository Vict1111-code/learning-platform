# Passive

### Introduction

Information gathering is one of the most important steps during a pentest, it can be considered the longest step.

### Objective

The goal of this project is for you to become more comfortable with open source investigative methods

### Advice

Before asking help, ask yourself if you have really thought about all the possibilities.  
https://en.kali.tools/all/?category=recon  
https://github.com/topics/osint-tools  
https://en.wikipedia.org/wiki/Open-source_intelligence  
https://en.wikipedia.org/wiki/Doxing

### Guidelines

You are going here to create your first passive recognition tool, you have the choice of language, however your program will have to recognize the information entered (FULL NAME, IP, @login).

For the case of the full name, it will have to recognize the entry: "Last name" and "First name", and then look in the directories for the telephone number and the address.

If it is the IP address, your tool should display at least the city and the name of the internet service provider.

If it is a username, your tool will have to check if this username is used in at least 5 known social networks.

The result should be stored in a result.txt file (result2.txt if the file already exists)

### Bonus

You can add more API features

### Usage

```
$> passive --help

Welcome to passive v1.0.0

OPTIONS:
    -fn         Search with full-name
    -ip         Search with ip address
    -u          Search with username

$> passive -fn "Jean Dupont"
First name: Jean
Last name: Dupont
Address: 7 rue du Progrès
75016 Paris
Number: +33601010101
Saved in result.txt

$> passive -ip 127.0.0.1
ISP: FSociety, S.A.
City Lat/Lon:	(13.731) / (-1.1373)
Saved in result2.txt

$> passive -u "@user01"
Facebook : yes
Twitter : yes
Linkedin : yes
Instagram : no
Skype : yes
Saved in result3.txt
```

### Submission and audit

Files that must be inside your repository:

- Your program source code.
- A README.md file, which clearly explains how to use the program.

Don’t hesitate to double-check the names of your folders and files to ensure they are correct!

> ⚠️ These methods and tools are for educational purposes only, so that you have a better understanding of how to protect against similar vulnerabilities. You must ensure that you do not attempt any exploit-type activity without the explicit permission of the owner of the machine, system or application. Failure to obtain permission risks breaking the law.

---

## Reconstruction learning guide

> Editorial teaching supplement only; the exact original 01edu statement above and [canonical audit](./audit/README.md) are preserved and retain assessment authority. This guide is defensive and for **authorized, isolated lab use only** — it adds concepts, safe-lab setup, detection and mitigation, and ethics context, not new offensive steps.

### Prerequisites

HTTP and REST basics, JSON parsing, and reading third-party API documentation. Familiarity with rate limits and API keys.

### Skills, Tech Stack & Concepts

**Open-source intelligence (OSINT)** concepts: the difference between passive collection (public records, directories, geolocation databases, social presence) and active probing. You practise input parsing (full name, IP, username), API integration, structured output to files (`result.txt`, `result2.txt`…), and careful handling of personal data.

### Lab setup & safety

Use **only** fictional or your own test data and public APIs within their terms of service. Do not compile dossiers on real people — that is the behaviour the audit's ethics section warns against. Treat every lookup as something you must be legally allowed to perform.

### Suggested learning milestones

1. Parse the three input modes and dispatch on the flag (`-fn`, `-ip`, `-u`).
2. For an IP, call a geolocation/ISP API and format city and provider.
3. For a username, check presence across a fixed set of public services and print yes/no per service.
4. Write each run's result to `result.txt`, falling back to `result2.txt`/`result3.txt` when a file exists.

### Detection & mitigation (defender's view)

The defensive lesson is reducing your own OSINT footprint: what metadata leaks through directories, profile pages and IP registration, and how individuals and organisations minimise it (privacy settings, WHOIS privacy, data-broker opt-outs).

### Independent checklist

- [ ] Each flag produces the documented fields for test inputs.
- [ ] Results are saved, and an existing result file causes a new numbered file.
- [ ] Only public, authorised sources are queried; no real individuals are targeted.

### Ethics & legal

Only ever act on systems, samples and data you own or are explicitly authorized to test, inside the isolated lab this project describes. The techniques here can be illegal and harmful if used elsewhere; the audit's own ethics section is part of the grade. When reporting a real issue, follow coordinated/responsible disclosure.

### Learning Resources

- [Open-source intelligence — Wikipedia](https://en.wikipedia.org/wiki/Open-source_intelligence)
- [Doxing — Wikipedia (what NOT to enable)](https://en.wikipedia.org/wiki/Doxing)
- [OSINT tools topic on GitHub](https://github.com/topics/osint-tools)
- [Original statement](./README.md) and [original audit](./audit/README.md)

---

**Navigation:** [↑ Cybersecurity projects](../INDEX.md) · [Curriculum map](../../README.md)
