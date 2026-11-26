## Gatecrashers

### Instructions

Unfortunately many of your guests started to invite plus ones, that started to invite plus ones, that started... to be short, everybody is inviting everybody and the situation is rapidly going out of control.

To fix this issue you will introduce a [Basic Access Authentication](https://en.wikipedia.org/wiki/Basic_access_authentication) on your server.

To modify the guest list now your friends will need to make authenticated requests. You decided that only your 3 best friends (`Caleb_Squires`, `Tyrique_Dalton` and `Rahima_Young`) will be able to modify the list. You also told them the secret password `abracadabra` in order to do that.

The request query will look like this `curl -u Caleb_Squires:abracadabra ...`.

The server should properly handle unauthorized requests using the error code `401`.

Apart for the authentication part your server's behavior should remain unchanged from `uninvited` exercise:
- You will listen to port `5000` and print a message containing the port you are using.
- For each **authorized** http `POST` request, your program should create the corresponding JSON file and store the contents of the body, and then provide the content as JSON in the HTTP response, if possible. 

### Example

To test your program, you should be able to expect the following behavior once your program is up and running.

Unauthorized attempt:

```shell
curl -i -X POST localhost:5000/Ricky_Banni -H "Content-Type: application/json" -d '{"answer": "yes", "drink": "juice", "food": "pizza"}'
HTTP/1.1 401 Unauthorized
Content-Type: application/json
Date: [date]
Connection: keep-alive
Keep-Alive: timeout=5
Transfer-Encoding: chunked

Authorization Required%
```

Authorized attempt:

```shell
curl -i -u Rahima_Young:abracadabra -X POST localhost:5000/Ricky_Banni -H "Content-Type: application/json" -d '{"answer": "yes", "drink": "juice", "food": "pizza"}'
HTTP/1.1 200 OK
Content-Type: application/json
Date: [date]
Connection: keep-alive
Keep-Alive: timeout=5
Transfer-Encoding: chunked

{
  "answer": "yes",
  "drink": "juice",
  "food": "pizza"
}
```

### Notions

- [HTTP protocol](https://developer.mozilla.org/en-US/docs/Web/HTTP)
- [HTTP Status Codes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status)
- [Node http package: createServer](https://nodejs.org/en/knowledge/HTTP/servers/how-to-create-a-HTTP-server/)
- [http.setHeader()](https://nodejs.org/api/http.html#requestsetheadername-value)

### Provided files

Download [`guests.zip`](../tell-me-how-many/resources/guests.zip) to have at your disposal the `guests` directory containing the files with the guest information. You must save it in your `gatecrashers` exercise directory to test your program on it.


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

`uninvited`.

## Skills, Tech Stack & Concepts

Node.js, JavaScript ES modules. **Focus:** Basic authentication. The `Authorization` header, base64 decoding of `user:password`, 401 responses, keeping previous behaviour.

### Implementation milestones

1. Parse `Authorization: Basic …` and decode it.
2. Allow only the three named friends with the given password.
3. Return 401 `Authorization Required` otherwise; keep the `uninvited` POST behaviour.

### Independent test matrix

- [ ] Unauthenticated POST → 401.
- [ ] Authorised POST stores and returns the JSON.
- [ ] Wrong password or unknown user → 401.

### Original audit and source boundaries

The pinned official subject has no public peer-audit file. Follow the statement's exact file names, arguments and output text; do not infer hidden test requirements.

## Learning Resources

- [MDN — HTTP authentication](https://developer.mozilla.org/en-US/docs/Web/HTTP/Authentication)
- [Wikipedia — Basic access authentication](https://en.wikipedia.org/wiki/Basic_access_authentication)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/gatecrashers); original Git blob `2424e581cb1e10b29dff005c3b6ceceb3c7bea39`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 9](../README.md) · [JavaScript Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
