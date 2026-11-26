## Movie List

### Introduction

When developing a fully functional app, you will most likely use some external files to display on your app. One of the most popular file types is `JSON`.

In this exercise, you will develop a fully functional app that uses `JSON` files to display information about movies. You will be given a [movies](movies.json) file with information about different movies.Your app needs to have the following features:

- Display the top rated movies with descending rating on the home page of the app.
- By tapping on a movie, a new route with more detailed information regarding the movie must be displayed.
- You need to include a `search bar` to search for movies by name. The search function must return movies whose name includes the entered string. For example, if "vatar" is searched, "Avatar" must be included in the response. The search function must work like **SQL's ilike** comparison.

### ListView

Create a `ListView` which will show the `image`, `title`, and `genre` of movies from the given [movies](movies.json) file. To create the `ListView`, you need to create a `Movie class` with the following properties:

```flutter
class Movie {
  final String genre;
  final String imdbRating;
  final String title;
  final String poster;

  Movie(this.genre, this.imdbRating, this.title, this.poster);
}
```

You also need to add a `fromJson method` to make a [JSON serialization](https://flutter.dev/docs/development/data-and-backend/json).

Once you have the `Movie class`, use [FutureBuilder](https://api.flutter.dev/flutter/widgets/FutureBuilder-class.html) to wait for data from the `JSON` file and then show it once it is loaded.

Here's an example of what your `ListView` should look like:

<center>
<img src="./resources/movieList.01.png?raw=true" style = "width: 210px !important; height: 420px !important;"/>
</center>

### Movie page

Create a page with detailed information about the movie.

The page should have an `image` of the movie and at least five parameters from the movie's information, i.e. the year it was filmed, main actors, and anything else you might consider useful. If the information doesn't fit on one page, use a scroll bar to show all the information.

The `appbar` in this page should have the name of the movie and a back button.

> Note: widgets should not be [overflowed](https://blog.flutterflow.io/preventing-layout-overflows/)!

### Bonus

- Make [navigation transitions](https://docs.flutter.dev/resources/platform-adaptations) when switching routes.
- Make [back navigation](https://docs.flutter.dev/resources/platform-adaptations#back-navigation).
- Animate [overscroll behaviour](https://docs.flutter.dev/resources/platform-adaptations#overscroll-behavior).
- Use a database to store movie data instead of a JSON file for better performance and scalability.

### Notions

- [Navigate with named routes](https://flutter.dev/docs/cookbook/navigation/named-routes)
- [Infinite scroll](https://pub.dev/packages/infinite_scroll_pagination)
- [ListView](https://api.flutter.dev/flutter/widgets/ListView-class.html)
- [Json Serialization](https://docs.flutter.dev/development/data-and-backend/json#serialization)
- [Routes/Push](https://docs.flutter.dev/development/ui/navigation)
- [AppBar actions](https://docs.flutter.dev/development/ui/widgets/material#AppBar)
- [Futures, async](https://dart.dev/codelabs/async-await)

---

## Skills, Tech Stack & Concepts

- **Tech stack:** Dart, Flutter SDK, widget tooling, and the dependencies required by the original task.
- **Skills and concepts:** Dynamic lists, rendering and scroll handling.
- **Prerequisites:** Dart variables, collections, functions and basic Flutter widgets; follow any additional original constraints.
- **Expected learning:** Implement the required screen or behavior, explain the widget/data flow, verify success and failure states, and satisfy the audit criteria.
- **Estimated difficulty:** Beginner–Intermediate (provisional).

## Curated Learning Resources

- [Task-topic official documentation](https://docs.flutter.dev/cookbook/lists/long-lists)
- [Flutter Widget Catalog](https://docs.flutter.dev/ui/widgets)
- [Dart language documentation](https://dart.dev/language)

Original references and audit requirements above remain unchanged.

## Dataset provenance

The adjacent [`movies.json`](./movies.json) is the **official** 01edu file from [`subjects/mobile-dev/movie-list/movies.json`](https://github.com/01-edu/public/blob/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/mobile-dev/movie-list/movies.json) (`01-edu/public@cf255dd8`, Git blob `fef25dbba9cebe14269a986384cb7ea1b1cd1c46`), recovered 2026-11-25. It replaces a four-record demonstration fixture that had been supplied while the official file was missing. It is a JSON array of 16 movies with OMDb-style fields (`Title`, `Year`, `Genre`, `Plot`, `imdbRating`, `Poster`, `Images`, …); poster and image URLs point to external hosts and need network access.

---

**Navigation:** [↑ Quest 2](../README.md) · [Flutter Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
