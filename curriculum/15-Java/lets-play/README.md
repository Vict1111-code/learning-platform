## Let's Play

### Objectives

You will be developing a basic CRUD (Create, Read, Update, Delete) API using Spring Boot with MongoDB, and it should adhere to RESTful principles. The application will contain user management and product management functionalities.

### Instructions

#### 1. Database Design

```mermaid
classDiagram
    User "1" -- "n" Product : Owns
    User : +String id
    User : +String name
    User : +String email
    User : +String password
    User : +String role
    Product : +String id
    Product : +String name
    Product : +String description
    Product : +Double price
    Product : +String userId
```

#### 2. API Development

You should provide a set of RESTful APIs to perform CRUD operations on both Users and Products. The APIs should be designed according to the REST standard. The "GET Products" API should be accessible without authentication.

#### 3. Authentication & Authorization

Implement a token-based authentication system. Only authenticated users can access the APIs. The users can have different roles (admin or user), and the API access should be controlled based on the user roles.

> 💡 Spring Security 

#### 4. Error Handling

The API should not return any 5XX errors. You should handle any possible exceptions and return appropriate HTTP response codes and messages.

#### 5. Security Measures

Implement the following security measures:

- Hash and salt passwords before storing them in the database.
- Validate inputs to prevent MongoDB injection attacks.
- Protect sensitive user information. Don't return passwords or other sensitive information in your API responses.
- Use HTTPS to protect data in transit.

### Bonus 

As an additional challenge, you could consider implementing the following features. Note that these are not required for the completion of the project but would provide additional learning opportunities:

- **Set appropriate CORS policies:** Implement Cross-Origin Resource Sharing (CORS) policies to manage the security of your application when it is accessed from different domains.
- **Implement rate limiting to prevent brute force attacks:** Use rate limiting to restrict the number of API requests a client can make in a given time. This can help prevent attacks and misuse of your application.

### Testing

Your project will be extensively tested for the following aspects:

- Correctness of the APIs.
- Proper implementation of authentication and authorization.
- The absence of 5XX errors.
- Implementation of the above-mentioned security measures.

In order for auditors to test your program, you will have to run your project using a code editor or provide a script to run it.

### Resources
[Spring initializer](https://start.spring.io/)
[Rest Documentation](https://docs.github.com/en/rest?apiVersion=2022-11-28)

---

## Reconstruction learning guide

> Editorial teaching supplement only; the exact original 01edu statement above and [canonical audit](./audit/README.md) are preserved and retain assessment authority.

### Prerequisites

The Java Piscine and REST fundamentals. This is the first Spring Boot project — install a JDK, Maven/Gradle and MongoDB (a local container is easiest).

### Skills, Tech Stack & Concepts

**Spring Boot REST APIs** with **MongoDB** (Spring Data), the User↔Product one-to-many model from the statement's class diagram, **token-based auth** with Spring Security (roles admin/user), global exception handling so no 5XX leaks, and the security baseline: password hashing+salting, input validation against NoSQL injection, never returning sensitive fields, HTTPS.

### Suggested implementation milestones

1. Model `User` and `Product` and wire Spring Data MongoDB repositories.
2. Expose CRUD endpoints following REST conventions; leave `GET products` public.
3. Add Spring Security with token auth and role-based access.
4. Add a global exception handler returning correct 4xx codes (never 5xx).
5. Hash+salt passwords, validate inputs, strip sensitive fields, serve over HTTPS.

### Independent test matrix

- [ ] CRUD on users and products behaves per REST semantics.
- [ ] Auth/authorization enforced; `GET products` works unauthenticated.
- [ ] No 5XX responses for handled error cases.
- [ ] Passwords are hashed+salted and never returned.

### Source and dependency caveats

The statement links `start.spring.io`; record the exact Spring Boot/Java versions. Use a disposable local MongoDB and never commit real credentials.

### Learning Resources

- [Spring Initializr](https://start.spring.io/)
- [Spring Data MongoDB reference](https://docs.spring.io/spring-data/mongodb/reference/)
- [Spring Security reference](https://docs.spring.io/spring-security/reference/)
- [Original statement](./README.md) and [original audit](./audit/README.md)

---

**Navigation:** [↑ Java projects](../INDEX.md) · [Curriculum map](../../README.md)
