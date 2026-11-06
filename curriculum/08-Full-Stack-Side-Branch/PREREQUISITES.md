# Full Stack Side Branch — Evidence-tiered prerequisites

> **Source verified:** Four parent projects with canonical audits. This is an editorial skill progression, not official Galaxy node-and-edge metadata.

| Project | Required stack / inputs | Preparation | Source dependency |
| --- | --- | --- | --- |
| [Mister Quiz](./mister-quiz/README.md) | PHP, Laravel and [starter archive](https://assets.01-edu.org/mister-quiz/mister_quiz.zip); optional question SQL seed | PHP, routes, Blade, migrations, MySQL, authentication | Original supplied starter code; **no requirement to finish Netfix or Shop** |
| [Netfix](./netfix/README.md) | Python, **Django 3.1.14** and [starter archive](https://assets.01-edu.org/netfix/netfix.zip) | Python, Django ORM, views, forms, templates and authorization | Original starter specifically begins with missing Customer model |
| [Shop](./shop/README.md) | **Ruby 3.0.0, Rails 6.1.3**, Devise and [starter archive](https://assets.01-edu.org/shop/shop.zip) | Ruby, Rails MVC, migrations, account authorization and session carts | Original supplied Rails app |
| [Stock Exchange Sim](./stock-exchange-sim/README.md) | **Any compiled language**; original process configurations and log checker | Discrete-event simulation, scheduling, resource reservation, parsing | No original prerequisite from three web apps; **13 official example files recovered and pinned in the source manifest** |

## Source/audit caveats

- Mister Quiz rank thresholds overlap at **5000 XP** in original wording. Quiz refresh/return must preserve unanswered question selection, and submission must update XP once.
- Netfix's `All in One` belongs to **company capabilities**, not a valid individual service category. Customer-only requests must include address/hours and cost.
- Shop demands item removal in its core requirements, while a bonus also mentions removing multiple instances of a product one by one; mandatory removal must not be downgraded to optional.
- Stock Exchange Sim's audit references `examples/simple`, `build`, `seller`, `fertilizer`, `errors` and checker logs. Neither its reconstructed folder nor the current original upstream folder lists these example files. Do **not** rewrite original audit links or manufacture test data without official provenance.

## Placement limits

The earlier historical target **nine** is not a source-confirmed count. The four local subject folders should be preserved until named authoritative Galaxy nodes and their original source paths justify additions or moves.
