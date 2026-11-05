## cl-camp4

### Instructions

"someone familiar"

Create a file `myfamily.sh`, which will show a subject's family (key: relatives).

- The quotes have to be removed.

- The subject will be decided depending on his ID which will be contained in the environment variable HERO_ID.

* Where to look : https://((DOMAIN))/assets/superhero/all.json

* What to use : curl, jq and others...

### Usage

```console
$ export HERO_ID=1
$ ./myfamily.sh
Marlo Chandler-Jones (wife); Polly (aunt); Mrs. Chandler (mother-in-law); Keith Chandler, Ray Chandler, three unidentified others (brothers-in-law); unidentified father (deceased); Jackie Shorr (alleged mother; unconfirmed)
$
```

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Beginner–Intermediate (editorial, not official).
- **Tech stack:** Bash, Unix shell, Git/GitHub and task-specific standard commands or jq/curl.
- **Skills and concepts:** Read an environment variable, filter JSON by numeric ID, navigate nested fields and print a raw relatives string.
- **Prerequisites:** `to-git-or-not-to-git`, `who-are-you`, Bash environment variables, `jq` and HTTP retrieval.
- **Expected learning outcomes:** Use the public Superhero API JSON in place of the course-domain placeholder. Verified ID 1 is A-Bomb and `connections.relatives` matches the original sample text; set `HERO_ID` in the shell and extract the nested relatives property without JSON quotes.
- **Validation and edge cases:** Test HERO_ID=1 against the supplied output; check the variable is passed to the querying process and that the script does not hardcode the example record.

## Learning Resources

- [Superhero JSON dataset](https://akabab.github.io/superhero-api/api/all.json)
- [Verified record 1](https://github.com/akabab/superhero-api/blob/master/api/id/1.json)
- [jq manual](https://jqlang.github.io/jq/manual/)
- [Bash environment](https://www.gnu.org/software/bash/manual/html_node/Environment.html)
