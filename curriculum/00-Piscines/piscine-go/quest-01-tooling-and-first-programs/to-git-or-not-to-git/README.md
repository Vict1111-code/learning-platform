# to-git-or-not-to-git — Inspect JSON with Bash and jq

> **Adapted learning exercise.** The original 01edu version depends on a course-specific `((DOMAIN))` dataset. The independent GitHub-based variant below uses a public, open-source superhero JSON dataset with the same expected record and output. The original instruction text is preserved in the appendix.

## Goal

Write `to-git-or-not-to-git.sh` to find the superhero with numeric ID `170` in a JSON dataset and print their **name**, **power**, and **gender** on three separate lines, in that order.

## Prerequisites and tools

- Bash and Git configured in the preceding Introduction exercise.
- `curl` for downloading a public JSON file and `jq` for inspecting/filtering JSON.
- Basic understanding of JSON arrays, objects, string and numeric values, paths, pipes, and stdout.

Check availability:

```bash
bash --version
curl --version
jq --version
```

## Step 1 — Obtain the dataset

Use the public [akabab Superhero API](https://github.com/akabab/superhero-api). For reproducible testing, download the verified **version-pinned** [all-superheroes JSON snapshot](https://cdn.jsdelivr.net/gh/akabab/superhero-api@0.3.0/api/all.json):

```bash
curl -fL https://cdn.jsdelivr.net/gh/akabab/superhero-api@0.3.0/api/all.json -o superheroes.json
```

Check that the file is valid JSON and inspect its first record:

```bash
jq type superheroes.json
jq '.[0] | keys' superheroes.json
```

An unversioned GitHub Pages endpoint is also published at `https://akabab.github.io/superhero-api/api/all.json`, but its accessibility could not be confirmed during the 2026-11-05 URL review; the version-pinned CDN endpoint above was successfully retrieved. Do not substitute an unrelated superhero dataset with a different ID scheme.

## Step 2 — Study the record structure

The verified public record for ID `170` is [Chameleon](https://github.com/akabab/superhero-api/blob/master/api/id/170.json). Its fields are **nested**:

```text
id                     170
name                   Chameleon
powerstats.power        28
appearance.gender       Male
```

The original course dataset's structure is not supplied in this repository. Therefore this adapted task explicitly uses the public dataset schema, not an assumption about the original course-hosted JSON structure.

## Step 3 — Write the script

Create a file named `to-git-or-not-to-git.sh` in the appropriate exercise directory.

Your Bash script must:

1. Read the downloaded `superheroes.json` file. Treat the JSON as an array of superhero objects.
2. Select the object whose numeric `id` is `170`.
3. Extract the `name`, `powerstats.power`, and `appearance.gender` values in that order.
4. Print **plain values**, one per line, without surrounding JSON quotes, extra headings, or debug output.

Use `jq` to perform the JSON selection and extraction. The exercise tests your ability to navigate the data structure, so the finished `jq` expression is intentionally not provided here.

### Expected output

```console
$ bash to-git-or-not-to-git.sh
Chameleon
28
Male
```

## Step 4 — Validate and submit through GitHub

Check Bash syntax, output, and repository status:

```bash
bash -n to-git-or-not-to-git.sh
bash to-git-or-not-to-git.sh
git status
```

Commit and push your script using the repository created during Introduction. Keep the dataset as a local exercise input; committing the complete third-party dataset is optional and not required for this task. If you choose not to commit the dataset, document the download command so the exercise can be reproduced.

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Beginner (editorial, not an official 01edu rating).
- **Tech stack:** Bash, Git, GitHub, `curl`, `jq`, JSON.
- **Core concepts:** JSON arrays and nested objects, numeric-ID filtering, object-property access, shell commands and pipelines, standard output, local versus remote data.
- **Prerequisites:** Complete the GitHub Introduction exercise; know how to run Bash scripts and inspect text files.
- **Expected learning:** Download structured data, inspect its schema, query a target record by ID, and produce precisely formatted terminal output.
- **Validation:** Confirm numeric ID `170` and the three expected lines. Check syntax with `bash -n`. Distinguish GitHub repository submission from any official 01edu grading mechanism.

## Learning Resources

- [jq manual — Filtering and field access](https://jqlang.org/manual/)
- [curl documentation](https://curl.se/docs/)
- [JSON specification — RFC 8259](https://www.rfc-editor.org/rfc/rfc8259)
- [Superhero API — Source repository](https://github.com/akabab/superhero-api)
- [Superhero API — Dataset and routes](https://github.com/akabab/superhero-api/blob/master/api/readme.md)
- [Verified character JSON — ID 170](https://github.com/akabab/superhero-api/blob/master/api/id/170.json)

---

## Historical source — Original 01edu instructions (unaltered)

The original course-specific instructions are kept below for traceability. The `((DOMAIN))` URL is a placeholder that is not independently usable without the course platform.

## to-git-or-not-to-git

### Instructions

Write in a file `to-git-or-not-to-git.sh` the command that will show the `name`, `power` and `gender` of the superhero with the `id: 170`.

- Where to look : [superhero](<https://((DOMAIN))/assets/superhero/all.json>)

The output should be exactly like the example below:

```console
$ bash to-git-or-not-to-git.sh
Chameleon
28
Male
$
```

---

**Navigation:** [↑ Quest 1](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
