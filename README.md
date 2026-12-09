# Haystack

> **Documentation only.** This repository contains public product documentation and legal pages. The Discord application implementation is not included in this repository.

Haystack is a public Discord paper trading app for learning, competition, and community fun.

**Start here:** [Haystack user guide](https://tilhr.github.io/haystack/)

[Discord Discovery](https://discord.com/discovery/applications/1511935445385220167) · [Service notice](https://tm44.link/haystack)

Haystack lets users check market quotes, build simulated portfolios, make paper trades, view trade history, and compete on server leaderboards — all with no real money, no broker connection, and no financial advice.

## Features

* Real market quote lookup
* Simulated paper trading
* Per-user paper portfolios
* Per-server portfolio separation
* Trade history
* Server leaderboards
* Auto-pricing for paper buys and sells
* Rate limiting for public use
* User data deletion command

## Commands
### Getting Started

* `/about` — What Haystack is
* `/help` — Show the command list
* `/support` — Support and project links

### Market Data

* `/quote` — Get a market quote by ticker

### Paper Trading

* `/balance` — Show your paper cash balance
* `/paperbuy` — Buy shares in your paper portfolio
* `/papersell` — Sell shares from your paper portfolio
* `/portfolio` — Show your paper holdings
* `/trades` — Show recent paper trades
* `/leaderboard` — Show this server's paper trading leaderboard

### Data

* `/delete_my_data` — Delete your Haystack paper trading data for the current server

## Important Disclaimer

Haystack is paper trading only.

Haystack does not place real trades, does not connect to broker accounts, and does not provide financial advice. All trades, balances, portfolios, and leaderboard values are simulated.

Market data may be delayed, inaccurate, unavailable, or incomplete.

## Legal

* [Terms of Service](https://tilhr.github.io/haystack/terms.html)
* [Privacy Policy](https://tilhr.github.io/haystack/privacy.html)

## Status

Haystack is documented as a public beta. This repository does not establish live application availability; see the [service notice](https://tm44.link/haystack).

---

Powered by Barndoor.
Created by @tilhr.
## Engineering and support

This repository publishes the user-facing documentation for Haystack. It does not contain the application backend, operational configuration, or user data. Feature descriptions document intended product behavior rather than independently reproducible implementation guarantees.

For security concerns, see [SECURITY.md](SECURITY.md). For an overview of the public documentation boundary, see [docs/architecture.md](docs/architecture.md).
