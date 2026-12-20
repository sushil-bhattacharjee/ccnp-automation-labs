# 1.6 practice APIs: documentation

Two APIs to practise on. Read this before you write code, as you would with any real API.

## 1. Offline API (this folder)

Run it: `python3 mock_api.py` (Python standard library only), then open its documentation:

- **http://127.0.0.1:8080/docs**: a page listing every endpoint, its body and its answers
- **http://127.0.0.1:8080/openapi.json**: the same as an OpenAPI 3.1 file, for programs

| Method | Path | Token | What it does |
|---|---|---|---|
| POST | `/api/login` | no | `{"username": "netops", "password": "lab123"}` → `{"token": "…", "expires_in": 30}` |
| GET | `/api/devices?page=&per_page=` | Bearer | 12 devices, one page at a time; follow `next` until it is `null` |
| GET | `/api/devices/{name}` | Bearer | one device, `404` if none |

- **Token:** send `Authorization: Bearer <token>` on every GET. It lives 30 seconds, then `401`: log in again.
- **Rate limit:** 5 requests per 10 seconds, then `429` with a `Retry-After` header (seconds to wait).
- **Errors:** `400` body not JSON · `401` bad login or token · `404` not found · `429` too many requests.
  Every error body is `{"error": "…"}`.

## 2. The live API on ccnp-automation.hitech007.ai

Your own key, real OAuth 2.0 tokens. Make the key on the 1.6 REST API page (signed in).

- **Documentation (Swagger UI, "Try it out"):** https://ccnp-automation.hitech007.ai/api/practice/docs
- **OpenAPI 3.1:** https://ccnp-automation.hitech007.ai/api/practice/openapi.json

| Method | Path | Token | What it does |
|---|---|---|---|
| POST | `/api/practice/login` | no | `{"api_key": "hk_live_…"}` → `access_token` (60 s) + `refresh_token` |
| POST | `/api/practice/token` | no | `grant_type=refresh_token&refresh_token=…` → a new pair (the old refresh token stops working) |
| GET | `/api/practice/me` | Bearer | who you are on the site |
| GET | `/api/practice/devices` | Bearer | 12 practice routers, paginated (`per_page` 1 to 10) |
| GET | `/api/practice/devices/{name}` | Bearer | one router |
| GET | `/api/practice/chapters`, `/chapters/{n}` | Bearer | the course chapters, sections and page links |
| GET | `/api/practice/videos` | Bearer | video titles and page links, paginated |

- **Rate limit:** 5 requests per 10 seconds per student, then `429` + `Retry-After`.
- **The key** lives 30 minutes (or 60). Never write it in a script: read it with `getpass` or from an environment variable.

## Run the examples against the live API

In the examples set `BASE = "https://ccnp-automation.hitech007.ai/api/practice"` and log in with
`{"api_key": API_KEY}` instead of username and password. Everything else stays the same; the token lives 60 s instead of 30.
