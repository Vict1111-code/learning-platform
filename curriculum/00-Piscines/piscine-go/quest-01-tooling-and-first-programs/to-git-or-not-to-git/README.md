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

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Beginner (editorial, not official).
- **Tech stack:** Bash, jq or another course-permitted JSON query tool.
- **Skills and concepts:** JSON object fields, filtering by numeric identifier, selecting fields, exact output layout.
- **Prerequisites:** Simple shell commands, pipes and JSON object structure.
- **Expected learning outcome:** Print the record's name, power and gender in the specified order.
- **Audit status:** No separate `audit/README.md` was found in the current exercise directory; validate against original instructions and supplied examples.

### Implementation considerations

The `((DOMAIN))` text is a course-platform placeholder, not a public URL.

## Learning Resources

- [jq Manual](https://jqlang.github.io/jq/manual/)
- [JSON RFC 8259](https://www.rfc-editor.org/rfc/rfc8259)
