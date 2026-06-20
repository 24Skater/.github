<div align="center">

<br>

# Steward

### Open-source church operations, built to last.

<br>

*Free forever for self-hosted. Built with care for the people who run the mission.*

<br>

</div>

---

## The Steward Family

| App | What it does | License |
|-----|-------------|---------|
| [**Steward · Congregation**](https://github.com/24Skater/StewardChMS) | Church management — members, giving, events, worship, check-in | AGPL-3.0 |
| [**Steward · Register**](https://github.com/24Skater/stewardpos) | Point of sale for church bookstores and ministry retail | AGPL-3.0 |
| [**Steward · Table**](https://github.com/24Skater/steward-table) | Order fulfillment for tamale sales, pupusa fundraisers, and ministry food events | AGPL-3.0 |
| [**Steward · VBS**](https://github.com/24Skater/vbs-app) | Vacation Bible School — registration, check-in, and attendance | AGPL-3.0 |
| [**steward-brand**](https://github.com/24Skater/steward-brand) | Shared design system — tokens, components, and icons | MIT |

---

## Our Philosophy

Church software should feel like a calm, capable teammate — not enterprise software that needs an IT department.

Every Steward app is built around three commitments:

1. **Your data stays yours.** Self-host everything. Bring your own database, your own Stripe keys, your own email provider.
2. **No platform fees.** When your congregation pays for tamales or donations, every dollar goes to your ministry.
3. **Open source, always.** Audit the code, fork it, run it forever. The AGPL license ensures no one can lock you in.

---

## Getting Started

Each app has its own quickstart in its README. The typical setup for any Steward app:

```bash
git clone https://github.com/24Skater/<app-name>.git
cd <app-name>
cp .env.example .env   # fill in your database URL and secrets
docker compose up -d
```

For self-hosted upgrade instructions, see the [Upgrade Guide](https://github.com/24Skater/steward-brand/blob/main/UPGRADE.md).

---

## Design System

All Steward apps share a single design system: **[steward-brand](https://github.com/24Skater/steward-brand)**.

If you are building an integration, plugin, or companion app for the Steward ecosystem, you can use the same tokens and components to match the look and feel. See the [Migration Guide](https://github.com/24Skater/steward-brand/blob/main/MIGRATION.md) for integration instructions.

---

## Contributing

We welcome contributions to any Steward app. See the `CONTRIBUTING.md` in each repository for the specifics. The short version:

- Bug fixes are always welcome, no prior issue needed
- New features: open an issue first to discuss
- Design system changes: see [steward-brand CONTRIBUTING.md](https://github.com/24Skater/steward-brand/blob/main/CONTRIBUTING.md)

---

<div align="center">

*Built by volunteers, for volunteers. Maintained with care for the churches that depend on it.*

</div>
