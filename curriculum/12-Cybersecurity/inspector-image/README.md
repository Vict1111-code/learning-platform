# Inspector Image

![](image.jpeg)

### Objective

Discover a new method of passive analysis

Discover some basic image recognition approaches

See what steganography is, and what information an image can hide

### Advice

I strongly advise to do this project in Python  
https://en.wikipedia.org/wiki/Steganography  
https://en.wikipedia.org/wiki/Exif

### Instructions

Your program should show the pgp key which is hidden in the image

The location where this photo was taken

- The project has to be written in an interpreted language (I highly recommend Python).

This project will help you discover:

- Image recognition
- Steganography
- Metadata

### Bonus

You can add more features in this order:

- Added more steganography methods

- Added GUI (Tkinter, QT and GTK are allowed)

- Facial recognition on two images compared(OpenCV is allowed)

- Other advanced features.

### Usage

```
$>  image -map image.jpeg
Lat/Lon:	(13.731) / (-1.1373)

$> image -steg image.jpeg
-----BEGIN PGP PUBLIC KEY BLOCK-----
Version: 01

mQENBGIwpy4BCACFayWXCgHH2QqXkicbqD1ZlMUALpyGxDFiWh1SErFUPJOO/CgU
2688bAd26kxDSGShiL9YUOQJ6MS+zJ0KlBkeKPoQlPHRBVpH7vjcRbZNgDxd82uE
7mhM6AH+W3fAim/PhU3lm661UGMCHM3YLupa/N0Dhhmfimtg+0AimCoXk6Q6WJxg
ao8XY1Wqacd2L0ssASY5EkMahNgtX0Ri8snbTlImd5Jq/sC4buZq96IlxyhtX0ew
zD/md0U++8SxG9+gi+uuImqV8Wq1YHvJH5BtIbfcNG9V00+03ikEX9tppKxCkhzx
9rSqvyH6Uirs3FVhFtoXUSg8IeYgSH6p5tsVABEBAAG0CDAxQDAxLjAxiQEcBBAB
AgAGBQJiMKcuAAoJEAJuInmYDhhbO3gIAITZhEtLBj524y1oeBKI5fZDwgCQum6B
D9ZaUq1+dI98HsiRAiUqw1YbuJQgeUVGCmqXeC3E7VTPCPZsaCLfWWZVeosRIqB8
PwGxcY6vXHYR4S6T8rHwsNASw+Vo2pmQIGn4tABmtyappqJbwSz+5yg73DjYXiX/
e/f6i9nrFFsfMjjKd71cAyHjV8u0z7fGDXpR22vo7CdloXMxsZRyHjd/4ofUgvu0
6hWYG2zBWTXpwaYRU9u1NCr1gfKnukm8gbILSSgjr8pQ3OLWHleJXc0sCEJFKSbg
+I0KJP7Ccrxy0MaKYk0T0tYbBrvqQCzXqzAqcjn+1GoDDS1J8WBJopM=
=N8hc
-----END PGP PUBLIC KEY BLOCK-----
$>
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

An interpreted language (Python recommended), image libraries, and basic familiarity with image file formats. This is the older, shorter statement of the image-forensics project; the fuller version is [`image-inspector`](../image-inspector/README.md).

### Skills, Tech Stack & Concepts

**Image forensics**: reading EXIF metadata (including geolocation), and detecting data hidden by **steganography** (here, a PGP key inside an image). Passive analysis — you only read the provided file.

### Lab setup & safety

Analyse only the bundled `image.jpeg`. No network or third-party systems are involved.

### Suggested learning milestones

1. Load the image and extract EXIF metadata; print the GPS latitude/longitude.
2. Detect and extract the hidden PGP key block via the expected steganography method.
3. Match the `-map`/`-steg` output format in the usage block.

### Detection & mitigation (defender's view)

Defensive angle: metadata leakage is a privacy risk — note how stripping EXIF before publishing images prevents location disclosure.

### Independent checklist

- [ ] `-map` prints the latitude/longitude the audit expects.
- [ ] `-steg` prints the PGP key block in the shown format.
- [ ] The README explains EXIF and steganography and the privacy lesson.

### Ethics & legal

Only ever act on systems, samples and data you own or are explicitly authorized to test, inside the isolated lab this project describes. The techniques here can be illegal and harmful if used elsewhere; the audit's own ethics section is part of the grade. When reporting a real issue, follow coordinated/responsible disclosure.

### Learning Resources

- [Exif — Wikipedia](https://en.wikipedia.org/wiki/Exif)
- [Steganography — Wikipedia](https://en.wikipedia.org/wiki/Steganography)
- [Pillow (Python imaging library) docs](https://pillow.readthedocs.io/en/stable/)
- [Original statement](./README.md) and [original audit](./audit/README.md)

---

**Navigation:** [↑ Cybersecurity projects](../INDEX.md) · [Curriculum map](../../README.md)
