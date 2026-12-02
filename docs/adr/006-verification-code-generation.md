# 006. Verification code generation and storage

## Status

Proposed, 2026-12-02

## Context

OsijekHousing needs to confirm that a landlord controls the email address they register with. The usual way to do this is to send a short code to that address and ask the user to type it back. This raises several questions that have to be answered together: how the code is generated, how long it stays valid, where it is stored, and how we stop people from abusing the feature.

The feature can be abused in two ways. An attacker can guess codes for an address they do not control, and an attacker can use our site to flood someone else's inbox by repeatedly requesting codes. Both risks exist because the endpoint that sends codes and the endpoint that checks them are reachable without being logged in.

The project is small and runs as a single Python backend. There is no dedicated infrastructure for caching or queues, and the team has limited time, so the solution should be simple to read and to maintain. At the same time, a code that is short enough to type is also short enough to guess, so the limits around it matter more than the code itself. These two forces pull against each other: a long code is safer but annoying to type, and a strict limit is safer but can lock out a legitimate user who mistypes.

Several options were realistic:

- A random code of digits only, for example six digits. It is the easiest to type, but it has only one million possible values.
- A random code from an alphabet without easily confused characters. It is slightly harder to type but has far more possible values, and it can still be read from an email without ambiguity.
- A link containing a long random token, instead of a code. It is very hard to guess and needs no typing, but it requires a page that handles the link and is awkward when the user opens the email on a different device than the one they registered on.
- Storing the code as plain text, as a plain hash, or as a keyed hash. Plain text is the simplest. A plain hash of a short code can be reversed in seconds by trying every possibility, so it protects very little if the store leaks.

## Decision

We will generate a verification code of six characters, drawn with Python's `secrets` module from the alphabet `ABCDEFGHJKMNPQRSTUVWXYZ23456789`. This alphabet leaves out the characters `0`, `O`, `1`, `I` and `L`, which are easily confused when reading an email. It has 31 characters, so there are about 887 million possible codes. User input is trimmed and converted to upper case before comparison, so the case in which the user types the code does not matter.

A code is valid for five minutes. After three wrong attempts it stops working and the user has to request a new one. Each email address has at most one active code, so requesting a new code replaces the previous one. An address may be sent at most three codes in any fifteen-minute window, and a request over that limit is rejected with a `TooManyRequests` error, which the endpoint should translate into HTTP 429. Together these limits allow at most nine guesses per address in fifteen minutes.

We will never store the code itself. We store an HMAC-SHA256 of the email address and the code, computed with a secret key that is read from the `CODE_SECRET` environment variable. A code is deleted when it is used successfully, when it expires, and when the wrong-attempt limit is reached. Comparison of hashes uses `hmac.compare_digest`.

The code lives in two modules. `code_generator.py` generates codes, applies the limits, stores the hashes and verifies submitted codes. `email_templates.py` builds the email text and sends it through the existing `mailer` module. The state is kept in process memory, protected by a lock, because the application currently runs as a single process.

We chose a code over a link because it works regardless of which device the user reads the email on, and we chose a keyed hash over a plain hash because a short code is trivially recovered from an unkeyed hash. The rate limits, rather than the length of the code, are what make guessing impractical: nine guesses against 887 million values gives an attacker roughly a one in 98 million chance per fifteen minutes.

## Consequences

Users get a code that is easy to read and type, and the limits make both guessing and inbox flooding impractical. If the in-memory store were leaked, the hashes alone would not reveal the codes without `CODE_SECRET`. The code is small, has no extra infrastructure, and the separation between generation and email content means the email text can be changed without touching the security logic.

Keeping state in process memory has real costs. All active codes and the send log are lost when the server restarts, and users in that moment have to request a new code. If the application is ever run with more than one worker process, each process has its own state, so a code issued by one process cannot be verified by another and the rate limits can be bypassed. Expired entries are only removed when the same address is used again, so memory grows slowly with the number of distinct addresses.

Everyone running the application now has to provide `CODE_SECRET` as an environment variable, and the application fails at startup if it is missing. Changing the secret invalidates all active codes, which is acceptable given the five-minute lifetime. The `mailer.send_email` function must send the body as HTML, otherwise users will see raw tags. The endpoint that calls the code generator has to catch `TooManyRequests` and return HTTP 429.

We should revisit this decision if the application is deployed with more than one process, if we add a cache or database that would be a more natural home for the state (for example Redis with a time-to-live of 300 seconds), or if abuse shows that the limits need to be stricter, for example by also limiting requests per IP address.