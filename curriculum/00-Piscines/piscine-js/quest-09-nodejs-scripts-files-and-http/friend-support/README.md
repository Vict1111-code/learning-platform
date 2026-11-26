## friend-support

### Instructions

The workload to organize this party is becoming too much to be handled by a single person. It is time to let a friend support you.

Create a `friend-support.mjs` program that will open a server to remotely access the guest list stored on your computer. Your program will need to handle HTTP `GET` requests.

Here below the description of the expected behaviors of your program:

- It has to listen on port `5000`, and it will have to print a simple message on the console as soon as it starts, specifying the listening port;
- Its HTTP response should always contain a coherent status code depending on the handling of the received HTTP request. More specifically, your server should be able to respond with the following status codes: `200`, `404` and `500`;
- The responses will always be JSON and this information should be included in the HTTP response;
- For each HTTP request, your program should try to open the corresponding guest JSON file and provide the content as JSON in the HTTP response, if possible. When the guess specified in the request is not found, the server should return an object with the attribute `error` defined as `guest not found`;
- If for any reason the server fails, the response should be an object with an attribute `error` specified as `server failed`.

### Example

To test your program, you should be able to expect the following behavior once your program is up and running.

```shell
curl localhost:5000/Elis_Galindo
{
  "answer": "no",
  "drink": "soft",
  "food": "veggie"
}
```

### Notions

- [HTTP protocol](https://developer.mozilla.org/en-US/docs/Web/HTTP)
- [HTTP Status Codes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status)
- [Node http package: createServer](https://nodejs.org/docs/latest-v16.x/api/http.html#http_http_createserver_options_requestlistener)
- [http.setHeader()](https://nodejs.org/api/http.html#requestsetheadername-value)

### Provided files

Download [`guests.zip`](../tell-me-how-many/resources/guests.zip) to have at your disposal the `guests` directory containing the files with the guest information. You must save it in your `friend-support` exercise directory to test your program on it.


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

Quest 05 asynchronous JavaScript; `tell-me-vip`.

## Skills, Tech Stack & Concepts

Node.js, JavaScript ES modules. **Focus:** An HTTP server for reading data. `http.createServer`, routing by URL path, status codes (200/404/500), JSON `Content-Type`.

### Implementation milestones

1. Listen on port 5000 and log the port.
2. Map `GET /Name` to `guests/Name.json` and return its JSON.
3. Return 404 for unknown guests and `{"error": "server failed"}` with 500 on errors.

### Independent test matrix

- [ ] `curl localhost:5000/Elis_Galindo` returns the guest JSON with status 200.
- [ ] Unknown names → 404 with a JSON body.
- [ ] Every response sets `Content-Type: application/json`.

### Original audit and source boundaries

The pinned official subject has no public peer-audit file. Follow the statement's exact file names, arguments and output text; do not infer hidden test requirements.

## Learning Resources

- [Node.js — http.createServer](https://nodejs.org/api/http.html#httpcreateserveroptions-requestlistener)
- [MDN — HTTP response status codes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/friend-support); original Git blob `42e04fd3988eca8e38b9bfb7f8899a0878686d4b`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 9](../README.md) · [JavaScript Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
