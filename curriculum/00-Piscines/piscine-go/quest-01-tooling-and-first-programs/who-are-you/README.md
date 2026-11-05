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
- **Tech stack:** Bash, curl, jq.
- **Skills and concepts:** HTTP data retrieval, JSON arrays and selection, shell pipelines, quoting and output format.
- **Prerequisites:** Basic Unix shell; prior JSON selection task.
- **Expected learning outcome:** Use the required `curl` and `jq` tools to retrieve the record for ID 70 and output its name only.
- **Audit status:** No separate `audit/README.md` was found in the current exercise directory; validate against original instructions and supplied examples.

### Implementation considerations

The dataset address uses the `((DOMAIN))` placeholder from the original platform.

## Learning Resources

- [curl Manual](https://curl.se/docs/manual.html)
- [jq Manual](https://jqlang.github.io/jq/manual/)
