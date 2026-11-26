## json-researcher

### Instructions

Create the script `json-researcher.sh` which will show the "name" and the "power" of the superhero with `id: 1`

- Where to look : https://((DOMAIN))/assets/superhero/all.json

- What to use : `curl` and `jq` and `grep`

- The output should be exactly like the example below but with the expected name

```console
$./json-researcher.sh | cat -e
  "name": "<...>",$
    "power": <...>,$
$
```

> Watch the videos:
>
> - [Pipes](https://www.youtube.com/watch?v=ou9o20pzxeg)

### Hints

With `curl` you can get the content of the file from the url:

```console
$ curl https://((DOMAIN))/assets/superhero/all.json
<...>
$
```

`jq` is a command-line utility that can slice, filter, and transform the components of a JSON file

```console
$cat fruit.json
{
  "name": "apple",
  "color": "green",
  "price": 1.0
}
$jq '.color' fruit.json
"green"
$
```

`grep` is a command-line utility for searching plain-text data sets for lines that match a regular expression.

```console
$cat fruit.json
{
  "name": "apple",
  "color": "green",
  "price": 1.0
}
$cat fruit.json | grep color
  "color": "green",
$
```

You may need to use pipes `(|)` and the logical operator `&&`.

> You have to use Man or Google to know more about commands flags, in order to solve this exercise!
> Google and Man will be your friends!


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`largest`](../largest/README.md).

## Skills, Tech Stack & Concepts

Bash on Linux. **Focus:** Fetching JSON with `curl` and filtering with `jq` and `grep`.

### Implementation milestones

1. Download `all.json`.
2. Select the hero with `id` 1 and print its name and power lines in the shown format.

### Independent test matrix

- [ ] Compare your output with the statement using `| cat -e` so stray spaces and missing newlines show up.

### Original audit and source boundaries

**Note:** The statement points at a campus `((DOMAIN))` host; outside 01Edu, recreate the referenced file locally and note the substitution.

The official subject has no public peer-audit file. Make scripts executable (`chmod +x`) and check output with `| cat -e`.

## Learning Resources

- [curl man page](https://curl.se/docs/manpage.html)
- [jq manual](https://jqlang.org/manual/)
- [GNU grep manual](https://www.gnu.org/software/grep/manual/grep.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/devops/json-researcher); original Git blob `1022cff19462ee111db52211f6b41a0300efef0d`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 1](../README.md) · [DevOps Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
