![Tests](https://github.com/kawus27/restful-booker-api-tests/actions/workflows/testy.yml/badge.svg)

# Restful-booker API tests

Automated API tests for [Restful-booker](https://restful-booker.herokuapp.com), a hotel booking API built for practicing API testing. Written in Python with pytest and requests, run automatically on every push with GitHub Actions.

## What is tested

| Area | Tests |
| --- | --- |
| Health check | API is up (`GET /ping`) |
| Authentication | token is created for valid credentials; no token and correct status for wrong password |
| Create | booking is created and returned with the sent data |
| Read | created booking can be fetched by id |
| Update | booking is updated with a valid token |
| Delete | booking is deleted with a valid token and no longer exists |
| Security | booking cannot be deleted without a token and still exists afterwards |
| Validation | booking without a required field is rejected (5 cases, parametrized) |

## Found bugs

Tests for these bugs check the correct behaviour and are marked `xfail`, so CI stays green and the bug stays documented. When a bug is fixed, pytest reports `XPASS`.

| # | Bug | Expected | Actual |
| --- | --- | --- | --- |
| 1 | Wrong password on `POST /auth` | `401 Unauthorized` | `200 OK` with `{"reason": "Bad credentials"}` |
| 2 | Missing required field on `POST /booking` (firstname, lastname, totalprice, depositpaid, bookingdates) | `400 Bad Request` | `500 Internal Server Error` |

### Non-standard but documented behaviour

These follow the API documentation, so the tests check the documented status:

- `GET /ping` returns `201 Created` (usually `200 OK`)
- `POST /booking` returns `200 OK` (usually `201 Created`)
- `DELETE /booking/{id}` returns `201 Created` (usually `200 OK` or `204 No Content`)

## Project structure

```
├── config.py           # base URL, credentials, headers
├── conftest.py         # fixtures: token, auth headers, test booking (with cleanup)
├── tests/
│   ├── test_ping.py
│   ├── test_auth.py
│   └── test_booking.py
└── .github/workflows/  # CI: tests run on every push
```

Every test creates its own data. The `booking_id` fixture creates a booking before the test and deletes it afterwards with `yield`, even if the test fails.

## How to run

```
python -m pip install -r requirements.txt
python -m pytest -v
```
