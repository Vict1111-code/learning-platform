# Package

Package can be used to organize and share a set of functions in Dart. It is simply a sharable library or modules.
Package is similar to Dart Application except that Dart Package does not have application entry point - `main`.
A minimal package consists of the following:

- `pubspec.yaml`: a metadata file that declares the package name, version, author, etc.
- `lib/`: a directory contains the public code of the package, at least one dart file.

### Instructions:

Create a Flutter package for your [Secure Notes app](../../quest-04-app-projects-and-security/secure-notes/README.md).
You should write your own package which will work with [`sqflite`](https://pub.dev/packages/sqflite) and have CRUD functionality.
Your package should consist of `Database` class and `Note` class which will allow easy access to SQLite database.

In the end you should be able to import it like:

```dart
import 'package:note/note.dart';

```

### Objective:

- Dealing with existing, large apps
- Reusing packages across multiple apps
- Local vs remote (git) packages

### Database.dart

```dart
class Database {
Database _db;

    Future create() async {
        Directory path = await getApplicationDocumentsDirectory();
        String dbPath = join(path.path, "database.db");

        _db = await openDatabase(dbPath, version: 1);
    }
}

```

Example of Database class, where you should create table `Note` with 4 parameters:

- `id`
- `title`
- `body`
- `date`

Database class should also have CRUD methods like `getAllNotes`, `deleteAllNotes`, `addNote`, `deleteNote`, `updateNote`.

- `getAllNotes()`
- `deleteAllNotes()`
- `addNote(note: Note)`
- `deleteNote(note: Note)`
- `updateNote(oldNote: Note, newNote: Note)`

### Note.dart

Model class for Note object.

```dart
class Note {
  int id;
  String title;
  String body;
  String date;

  Note({
    this.id,
    this.title,
    this.body,
    this.date;
  });

```

### Notions

[Developing packages with Dart](https://flutter.dev/docs/development/packages-and-plugins/developing-packages)

---

## Skills, Tech Stack & Concepts

- **Tech stack:** Dart language, Dart SDK and terminal; Flutter SDK where required by the source.
- **Skills and concepts:** Dart packages, imports and dependency structure.
- **Prerequisites:** Understand the previous foundational Dart concepts and follow the exercise's original input/output contract.
- **Expected learning:** Implement the specified program or function, reason about types and edge cases, and explain the solution against the original audit criteria.
- **Estimated difficulty:** Beginner–Intermediate (provisional).

## Curated Learning Resources

- [Dart language guide](https://dart.dev/language)
- [Dart functions](https://dart.dev/language/functions)
- [Dart classes](https://dart.dev/language/classes)
- [Dart collections](https://dart.dev/language/collections)

Original task references and audits remain preserved above.

---

**Navigation:** [↑ Quest 1](../README.md) · [Flutter Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
