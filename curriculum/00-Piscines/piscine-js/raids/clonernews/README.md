## clonernews

### Objectives
Technology is a rapidly evolving sector. As a programmer, it is not always easy to keep up to date with every new advancement.

Tech news (like Hacker News) is a really great way to keep up to date with the exponential evolution of technology, as well as tech jobs and much more. Some websites do not offer very appealing propositions to consume their media.

So your objective for this raid is to create an UI for the [HackerNews API](https://github.com/HackerNews/API).

You must handle at least:
- Posts: including:
  - [stories](https://github.com/HackerNews/API#ask-show-and-job-stories)
  - [jobs](https://github.com/HackerNews/API#ask-show-and-job-stories)
  - [polls](https://github.com/HackerNews/API#items)
- [comments](https://github.com/HackerNews/API#items): each comment must have the proper post parent.

Post and comments must be ordered by newest post to oldest.
You must not load all posts at once, so that you only load posts once the users need to see more posts. This can be done with the help of [events](https://developer.mozilla.org/en-US/docs/Web/Events).

The point of the project is to keep users updated, so we'll need to inform our users of changes to the data using [Live Data](https://github.com/HackerNews/API#live-data). Create a section that presents the newest information. You'll need to notify the user at least every 5 seconds, whenever the live data is updated.

Currently this API does not present a [rate limit](https://en.wikipedia.org/wiki/Rate_limiting), but that does not mean that you should abuse or overload the API.

Best ways you can avoid rate limiting:
- optimize your code to eliminate any unnecessary requests
- usage of a throttling/debouncing function to regulate the number of requests,

### Optional

You can handle sub-comments for stories, jobs and polls, by implementing nested comments.

---

## Reconstruction learning guide

> Editorial teaching supplement only; the exact original 01edu statement above and [canonical audit](./audit/README.md) are preserved and retain assessment authority.

### Prerequisites

JS Piscine Quests 05–06: Promises/`async`/`await`, `fetch`, DOM rendering and events. Read the [HackerNews API documentation](https://github.com/HackerNews/API) first.

### Skills, Tech Stack & Concepts

REST JSON APIs, item graphs (stories, jobs, polls, comments with parents), newest-first ordering, incremental loading on scroll or click, live-data polling of `updates`/`maxitem`, throttling and debouncing, request de-duplication and caching.

### Suggested implementation milestones

1. Fetch item ID lists and render a first batch of posts.
2. Add "load more" or infinite scroll so posts load only when needed.
3. Support stories, jobs and polls (with poll options); show comments under the correct parent, newest first.
4. Add a live section that checks the Live Data endpoints and notifies the user of changes **at least every 5 seconds**, as the statement requires, while throttling requests.
5. Cache fetched items and avoid duplicate requests.
6. Optional: nested sub-comments.

### Independent test matrix

- [ ] Initial load fetches only one batch, not the whole catalogue.
- [ ] Posts and comments are ordered newest to oldest; each comment belongs to its parent.
- [ ] Polls show their options.
- [ ] Live updates appear without a page reload, at least every 5 seconds when data changes.
- [ ] The network panel shows no duplicate requests for the same item.

### Source and dependency caveats

The project depends on the live public HackerNews Firebase API; results change over time. Respect the API even though it has no published rate limit.

### Learning Resources

- [HackerNews API](https://github.com/HackerNews/API)
- [MDN — Using the Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch)
- [MDN — Intersection Observer API](https://developer.mozilla.org/en-US/docs/Web/API/Intersection_Observer_API)
- [Original audit](./audit/README.md)
