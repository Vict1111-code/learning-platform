# Active

### Objective

In this project you will have to make a simple port scanner, which will tell you if the port is open or closed.
You must create the project from scratch.

### Advice

https://en.wikipedia.org/wiki/Nmap

### Bonus

Show the name of the service that uses the port

### Usage

```console
$>  tinyscanner --help
Usage: tinyscanner [OPTIONS] [HOST] [PORT]
Options:
  -p               Range of ports to scan
  -u               UDP scan
  -t               TCP scan
  --help           Show this message and exit.
$>  tinyscanner -u 20.78.06.364 -p 80
Port 80 is open
$> tinyscanner -t 127.0.0.1 -p 1604
Port 1604 is closed
$> tinyscanner -t 10.53.224.5 -p 80-83
Port 80 is open
Port 81 is open
Port 82 is close
Port 83 is open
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

Comfort with TCP/IP (ports, the TCP handshake, UDP), sockets in your language of choice, and CLI argument parsing. Read the [`passive`](../passive/README.md) project first for the reconnaissance context.

### Skills, Tech Stack & Concepts

**Port scanning fundamentals** — what an open vs closed vs filtered port means, the difference between a TCP connect scan and a UDP probe, service/port conventions (`/etc/services`), and why scope and rate limits matter. You build a small scanner from scratch, so you also practise socket programming, timeouts, and clean CLI design (`-p` range, `-t`/`-u`, `--help`).

### Lab setup & safety

Scan only `127.0.0.1` / `localhost` and hosts you own on an **isolated** network. Stand up your own listener (e.g. a local server on a chosen port) to produce a known-open port for testing. Never scan addresses you are not authorised to test — the example IPs in the statement are illustrative only.

### Suggested learning milestones

1. Open a TCP connection to one host/port and classify it open or closed from the connect result and a bounded timeout.
2. Add a port range (`-p 80-83`) and iterate, printing one line per port as the examples show.
3. Add UDP probing (`-u`) and explain why UDP results are less certain than TCP.
4. Implement `--help` exactly as the usage block specifies.
5. Bonus: map a port number to its service name from a local table.

### Detection & mitigation (defender's view)

From the blue-team side, note how a scanner looks in logs (bursts of SYNs, connection resets) and how rate limiting, firewalls and IDS/IPS detect and throttle scans. Understanding what you generate here is what lets a defender recognise it.

### Independent checklist

- [ ] `tinyscanner -t 127.0.0.1 -p <open>` reports open for a port you are listening on.
- [ ] A closed port reports closed within the timeout, not a hang.
- [ ] Port ranges and `--help` match the statement's output format.
- [ ] The tool refuses or is never pointed at hosts you do not own.

### Ethics & legal

Only ever act on systems, samples and data you own or are explicitly authorized to test, inside the isolated lab this project describes. The techniques here can be illegal and harmful if used elsewhere; the audit's own ethics section is part of the grade. When reporting a real issue, follow coordinated/responsible disclosure.

### Learning Resources

- [Nmap reference guide](https://nmap.org/book/man.html)
- [Port scanner — Wikipedia](https://en.wikipedia.org/wiki/Port_scanner)
- [IANA service name and port registry](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml)
- [Original statement](./README.md) and [original audit](./audit/README.md)

---

**Navigation:** [↑ Cybersecurity projects](../INDEX.md) · [Curriculum map](../../README.md)
