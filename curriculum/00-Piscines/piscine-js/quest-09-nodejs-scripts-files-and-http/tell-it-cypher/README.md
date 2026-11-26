## tell-it-cypher

### Instructions

FINALLY, you got the names.
But you could forget it... loose it... How could you write it without puting the surprise in danger?!

Create a `tell-it-cypher.mjs` script that:

- Takes a file as first argument
- Takes one of these keywords as second argument:
  - `encode`: convert your file to `base64`, then save the result in a `cypher.txt` file.
  - `decode`: convert your file from `base64`, then save the result in a `clear.txt` file.
- Could take a string as third argument and use it as the new file name. Extension must be precised.

### Notions

- [Node buffer: `.from()`](https://nodejs.org/docs/latest/api/buffer.html#buffer_static_method_buffer_from_string_encoding)
- [Node buffer: `.toString()`](https://nodejs.org/api/buffer.html#buffer_buf_tostring_encoding_start_end)


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

`tell-me-vip`.

## Skills, Tech Stack & Concepts

Node.js, JavaScript ES modules. **Focus:** Encoding with Buffers. `Buffer.from`, `toString('base64')`, decoding, optional output file name argument.

### Implementation milestones

1. Read the input file.
2. `encode` → base64 into `cypher.txt`; `decode` → plain text into `clear.txt`.
3. Use the optional third argument as the output name.

### Independent test matrix

- [ ] Encode then decode restores the original bytes.
- [ ] Custom output names are respected.
- [ ] Unknown keywords are handled.

### Original audit and source boundaries

The pinned official subject has no public peer-audit file. Follow the statement's exact file names, arguments and output text; do not infer hidden test requirements.

## Learning Resources

- [Node.js — Buffer](https://nodejs.org/api/buffer.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/tell-it-cypher); original Git blob `f04ee8f5fb8c9bcb6df6d234e2d713b079b5ac01`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 9](../README.md) · [JavaScript Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
