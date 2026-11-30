# Public architecture overview

Haystack is documented as a Discord paper-trading application. This is a conceptual view of documented behavior, not a verified deployment diagram.

```mermaid
flowchart LR
    U[Discord user] --> D[Discord interaction]
    D --> A[Haystack application]
    A --> M[Market data provider]
    A --> P[Simulated portfolios and trade history]
    A --> D
```

## Trust and data boundaries

- Discord interactions carry user and server context.
- The documented simulation separates portfolios by server and user.
- Market quotes come from external data services and may be delayed or unavailable.
- Balances and positions are simulated; no brokerage connection or real execution is documented.
- The public repository contains only documentation and legal pages; it intentionally excludes production configurations, credentials, and user records.

## Engineering verification targets

The public files do not demonstrate the implementation of authorization, tenant isolation, quote validation, transaction consistency, rate limiting, data retention or deletion. These are verification targets for the private application implementation, not claims of independently audited controls.

See the [privacy policy](../privacy.html), [terms](../terms.html) and [security policy](../SECURITY.md).
