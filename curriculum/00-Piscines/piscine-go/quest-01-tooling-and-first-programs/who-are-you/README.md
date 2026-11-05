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
- [jq manual](https://jqlang.github.io/jq/manual/)
- [curl documentation](https://curl.se/docs/)
