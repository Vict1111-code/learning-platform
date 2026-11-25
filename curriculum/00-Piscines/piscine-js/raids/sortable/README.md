## Sortable

### Instructions

You are a villain and your dream is to get rid of those annoying, yoga-pant-wearing, weird masked **superheroes**.
You never understood why some of them are considered to be superheroes, just because they are rich. Others annoy you with their philosophical speeches.

We've found _confidential_ information about those superheroes.

**Your task** is to build a web page to organize all the data about those smartypants. All that data can be found [here](https://rawcdn.githack.com/akabab/superhero-api/0.2.0/api/all.json) in `all.json`.

You must write all of the code from scratch. You are not allowed to rely on any frameworks or libraries like React, Vue, Svelte etc.

#### Fetching the data

In order to get the information, you should use `fetch`.
When you use `fetch` in JS, it always returns a `Promise`. We will look more deeply into that later on. For now, take a look at this:

```js
// This function is called only after the data has been fetched, and parsed.
const loadData = (heroes) => {
  console.log(heroes);
};

// Request the file with fetch, and the data will be downloaded to your browser cache.
fetch("https://rawcdn.githack.com/akabab/superhero-api/0.2.0/api/all.json")
  .then((response) => response.json()) // parse the response from JSON
  .then(loadData); // .then will call the `loadData` function with the JSON value.
```

#### Display

Not all the information is valuable at a glance, so we will only show some of the fields in a `<table>` element. The necessary data will be:

- Icon (`.images.xs`, should be displayed as images and not as a string)
- Name (`.name`)
- Full Name (`.biography.fullName`)
- Powerstats (each entry of `.powerstats`)
- Race (`.appearance.race`)
- Gender (`.appearance.gender`)
- Height (`.appearance.height`)
- Weight (`.appearance.weight`)
- Place Of Birth (`.biography.placeOfBirth`)
- Alignment (`.biography.alignment`)

The information must be displayed in multiple pages. Use a `<select>` input to chose the page size from `10`, `20`,`50`, `100` or `all results`.

The default page size selected option must be `20`.

#### Search

It must be possible to filter information by searching the name as a string. For example, searching _"man"_ should find all superheros with `"man"` in their name.

The search should be interactive. In other words, the results should be filtered after every keystroke. So we don't need a "search" button.

#### Sort

It will be valuable to sort the information in the table by any of its columns. Results should be sortable alphabetically or numerically.

- Initially all rows should be sorted by the column `name` by `ascending` order.
- The first click on a column heading will sort the table by the data in that column in `ascending` order.
- Consecutive clicks on a column heading will toggle between `ascending` and `descending`.
- Some of the columns are composed of strings, but represent numerical values. For example, when the `weight` column is sorted in ascending order, then `"78 kg"` must be displayed before `"100 kg"`.
- Missing values should **always** be sorted last, irrespective of `ascending` or `descending`.

> When dealing with heroes, **speed** is critical. All operations must be performed quickly, without slowing the browser down.

### Bonus

Additional features will be critical to your success. Here's a few which will give you a bigger boost:

- Specify the field that the search applies to.
- Custom search operators
  - `include`
  - `exclude`
  - `fuzzy`
  - `equal`, `not equal`, `greater than` and `lesser than` for numbers (including weight and height).
- Detail view. Clicking a hero from the list will show all the details and large image.
- A slick design. Spend some time improving the look and feel by playing around with CSS. Have fun with it.
- Modify the URL with the search term, so that if you copy and paste the URL in a different tab, it will display the same column filters. If you have implemented detail view, the state of which hero is displayed should also form part of the URL.

---

## Reconstruction learning guide

> Editorial teaching supplement only; the exact original 01edu statement above and [canonical audit](./audit/README.md) are preserved and retain assessment authority.

### Prerequisites

JS Piscine Quests 03, 05 and 06: higher-order array methods, `fetch` and Promises, DOM creation and event handling. No frameworks or libraries are allowed.

### Skills, Tech Stack & Concepts

Vanilla JavaScript, HTML `<table>` rendering, nested-object access, pagination with a `<select>` (10/20/50/100/all, default 20), live search on every keystroke, stable multi-type sorting (numeric strings such as `"78 kg"` vs `"100 kg"`), missing values always last, rendering performance.

### Suggested implementation milestones

1. Fetch `all.json` once; keep the raw array in memory.
2. Render the required columns (icon as `<img>`) for a page of results.
3. Add the page-size selector and page navigation; default 20.
4. Add interactive name search that filters as the user types.
5. Add column-header sorting: initial `name` ascending, toggling direction on repeated clicks; parse units for numeric columns; push missing values last in both directions.
6. Profile: re-render only the visible page.

### Independent test matrix

- [ ] Default view: 20 rows sorted by name ascending.
- [ ] Each page size, including "all results", works with search active.
- [ ] Sorting weight/height orders by numeric value, not string order.
- [ ] Missing values stay at the bottom in ascending and descending order.
- [ ] Typing quickly does not freeze the page.

### Source and dependency caveats

The data URL is a third-party CDN (`rawcdn.githack.com`, superhero-api 0.2.0); if it becomes unavailable, keep a local copy of `all.json` for practice and note the substitution. The audit links good practices on the historical `public.01-edu.org` host.

### Learning Resources

- [MDN — Using the Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch)
- [MDN — `Array.prototype.sort()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/sort)
- [MDN — `<table>` element](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/table)
- [Original audit](./audit/README.md)
