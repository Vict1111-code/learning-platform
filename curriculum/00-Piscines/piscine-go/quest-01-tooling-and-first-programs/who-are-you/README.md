# Who Are You? — Public JSON Investigation

> **GitHub-independent adaptation:** The original exercise references a private course URL. Use the public source specified here. Original 01edu instructions are preserved below for comparison.

## Adapted instructions

1. Use `curl` and `jq` to query the open-source [Superhero API](https://github.com/akabab/superhero-api) dataset.
2. Retrieve the complete JSON array from the verified version-pinned dataset at `https://cdn.jsdelivr.net/gh/akabab/superhero-api@0.3.0/api/all.json`, or download it once and then work locally.
3. Create `who-are-you.sh` that selects the object with numeric `id` equal to `70` and prints only its `name`.
4. The verified public record at [ID 70](https://github.com/akabab/superhero-api/blob/master/api/id/70.json) has the name `Batman`.

## Expected output

```console
$ bash who-are-you.sh | cat -e
"Batman"$
```

**Important:** The original example displays a quoted JSON string (`"name"`). Keep quotes when printing the selected value, unlike the earlier `to-git-or-not-to-git` adaptation that requests raw text. Learners should understand the difference between jq JSON output and raw output.

## Validation

Check the script using `bash -n who-are-you.sh`. Verify the original output format, stage the script, commit, and push to your GitHub repository. This is independent learning guidance, not an official 01edu grader.

---

## Historical source — Original 01edu instructions (unaltered)

## who-are-you

### Instructions

"You just woke up in a dark alley...
You can not remember who you are...
The only thought that comes to your mind is a tag that says: `subject Id: 70`"

Create the file `who-are-you.sh` which will remind you who you are by showing your name only.

- Where to look : https://((DOMAIN))/assets/superhero/all.json

- What to use : `curl` and `jq`

- The output should be exactly like the example below but with the expected name

```console
$./who-are-you.sh | cat -e
"name"$
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Beginner (editorial, not official).
- **Tech stack:** Bash, Unix shell, Git/GitHub and task-specific standard commands or jq/curl.
- **Skills and concepts:** Retrieve a JSON dataset over HTTP, select the record with numeric ID 70 and print its name in the source-prescribed representation.
- **Prerequisites:** Complete `to-git-or-not-to-git`; understand `curl`, `jq`, JSON arrays, IDs and shell output.
- **Expected learning outcomes:** Use the public Superhero API dataset in place of the course-only `((DOMAIN))` URL. Verified record 70 is Batman. The historical example displays `"name"` with quotes, so preserve the original formatting requirement rather than assuming the unquoted output used in the preceding task.
- **Validation and edge cases:** Run the script with Bash and inspect the result with `cat -e`; distinguish the quoted JSON string from an unquoted raw name.

## Learning Resources

- [Superhero JSON dataset](https://akabab.github.io/superhero-api/api/all.json)
- [Verified record 70](https://github.com/akabab/superhero-api/blob/master/api/id/70.json)
- [jq manual](https://jqlang.org/manual/)
- [curl documentation](https://curl.se/docs/)

---

**Navigation:** [↑ Quest 1](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
