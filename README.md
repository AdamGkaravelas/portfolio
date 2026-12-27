# Python automation & sports data

I’m Adamantios Gkaravelas. I build tools that check live sports data, deliver Telegram alerts and automate reporting.

## Selected projects

| Project | Problem I worked on |
| --- | --- |
| Basketball availability | A missing name on a partial team sheet can be mistaken for an injury. I built a tracker that distinguishes incomplete information from confirmed absences and reports player returns. |
| Live sports feeds | I built monitors that flag interrupted feeds and keep repeated updates from generating duplicate notifications. |
| Historical odds | I used PostgreSQL to reconstruct how prices changed before a match and compare the sequence with the final score. |
| Telegram subscriptions | I built a service that manages trials, payments, access and renewal reminders. |
| Invoice reporting | I built a personal demo with fictional invoices, SQLite and Google Sheets. Reviewers can preview overdue reminders and see them disappear after payment. |

## Run the examples

The public code uses fictional records and runs offline. My commercial systems, customer data and integration details stay private.

```sh
python demo.py
python -m unittest -v
```

Python 3.11 or newer. No packages, logins or API keys required.

| Example | What to check |
| --- | --- |
| [Catalog comparison](catalog.py) | A partial response cannot establish that an item was removed. |
| [Library returns](returns.py) | Replaying a receipt is harmless. Conflicting records are flagged without replacing the original. |
| [Workshop bookings](bookings.py) | Invalid dates and duplicate bookings are reported by line number. |

The [12 tests](test_examples.py) cover incomplete input, repeated events, conflicting records and calendar edge cases.

[Basketball box score audit](https://github.com/AdamGkaravelas/basketball-boxscore-audit) · [LinkedIn](https://www.linkedin.com/in/adamantios-gkaravelas-918467279/)
