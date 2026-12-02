<div align="center">

<img src="https://raw.githubusercontent.com/24Skater/.github/main/profile/assets/hero.svg" alt="Steward — open-source church operations, built to last." width="100%" />

<br /><br />

<a href="https://github.com/24Skater/StewardChMS"><img src="https://img.shields.io/badge/self--hosted-free_forever-E8B847?style=for-the-badge&labelColor=0D1B2E" alt="Self-hosted, free forever" /></a>
<a href="#get-started"><img src="https://img.shields.io/badge/docker-compose_up-E8B847?style=for-the-badge&logo=docker&logoColor=E8B847&labelColor=0D1B2E" alt="Runs with docker compose" /></a>
<a href="https://github.com/24Skater/steward-brand"><img src="https://img.shields.io/badge/one-design_system-E8B847?style=for-the-badge&labelColor=0D1B2E" alt="One shared design system" /></a>

</div>

<br />

<img src="https://raw.githubusercontent.com/24Skater/.github/main/profile/assets/divider-family.svg" alt="The family" width="100%" />

<div align="center">
<table>
  <tr>
    <td><a href="https://github.com/24Skater/StewardChMS"><img src="https://raw.githubusercontent.com/24Skater/.github/main/profile/assets/card-congregation.svg" alt="Steward Congregation: members, giving, events, worship and check-in" width="400" /></a></td>
    <td><a href="https://github.com/24Skater/stewardpos"><img src="https://raw.githubusercontent.com/24Skater/.github/main/profile/assets/card-register.svg" alt="Steward Register: point of sale for bookstores and ministry retail" width="400" /></a></td>
  </tr>
  <tr>
    <td><a href="https://github.com/24Skater/steward-table"><img src="https://raw.githubusercontent.com/24Skater/.github/main/profile/assets/card-table.svg" alt="Steward Table: orders for tamale sales and ministry food fundraisers" width="400" /></a></td>
    <td><a href="https://github.com/24Skater/StewardVBS"><img src="https://raw.githubusercontent.com/24Skater/.github/main/profile/assets/card-vbs.svg" alt="Steward VBS: Vacation Bible School sign-up, check-in and attendance" width="400" /></a></td>
  </tr>
  <tr>
    <td><a href="https://github.com/24Skater/steward-display"><img src="https://raw.githubusercontent.com/24Skater/.github/main/profile/assets/card-display.svg" alt="Steward Display: lobby screens, announcements and church signage" width="400" /></a></td>
    <td><a href="https://github.com/24Skater/steward-brand"><img src="https://raw.githubusercontent.com/24Skater/.github/main/profile/assets/card-brand.svg" alt="Steward Brand: shared tokens, components and icons for every app" width="400" /></a></td>
  </tr>
</table>
</div>

<br />

<img src="https://raw.githubusercontent.com/24Skater/.github/main/profile/assets/divider-why.svg" alt="Why Steward" width="100%" />

<img src="https://raw.githubusercontent.com/24Skater/.github/main/profile/assets/pillars.svg" alt="Three commitments: your data stays yours, no platform fees, open source always." width="100%" />

<br />

> [!NOTE]
> Church software should feel like a calm, capable teammate, not enterprise software that needs an IT department.

```mermaid
flowchart LR
    brand(["🎨 steward-brand<br/>tokens · components · icons"])
    brand --> chms["⛪ Congregation"]
    brand --> pos["🧾 Register"]
    brand --> table["🍲 Table"]
    brand --> vbs["☀️ VBS"]
    brand --> display["🖥️ Display"]
    chms & pos & table & vbs & display --> you[("🔐 Your server<br/>your database · your keys")]

    classDef gold fill:#0D1B2E,stroke:#E8B847,color:#F8F4EA,stroke-width:2px
    classDef home fill:#E8B847,stroke:#0D1B2E,color:#0D1B2E,stroke-width:2px
    class brand,chms,pos,table,vbs,display gold
    class you home
```

<br />

<a id="get-started"></a>
<img src="https://raw.githubusercontent.com/24Skater/.github/main/profile/assets/divider-start.svg" alt="Get started" width="100%" />

Every Steward app installs the same way. Pick one from the family above and:

```bash
git clone https://github.com/24Skater/<app-name>.git
cd <app-name>
cp .env.example .env   # add your database URL and secrets
docker compose up -d
```

> [!TIP]
> Each app's README has its own quickstart. When a new version comes out, follow the [Upgrade Guide](https://github.com/24Skater/steward-brand/blob/main/UPGRADE.md).

<br />

<img src="https://raw.githubusercontent.com/24Skater/.github/main/profile/assets/divider-build.svg" alt="Build with us" width="100%" />

<table>
  <tr>
    <td width="33%" valign="top">
      <h3>🐛 Fix a bug</h3>
      Always welcome. No issue needed first, just open a pull request.
    </td>
    <td width="33%" valign="top">
      <h3>✨ Add a feature</h3>
      Open an issue first so we can talk it through before you build.
    </td>
    <td width="33%" valign="top">
      <h3>🎨 Match the look</h3>
      Building a companion app? Use <a href="https://github.com/24Skater/steward-brand">steward-brand</a> and the <a href="https://github.com/24Skater/steward-brand/blob/main/MIGRATION.md">Migration Guide</a>.
    </td>
  </tr>
</table>

<sub>Each repository's <code>CONTRIBUTING.md</code> has the details. For design system changes, see <a href="https://github.com/24Skater/steward-brand/blob/main/CONTRIBUTING.md">steward-brand's guide</a>.</sub>

<br /><br />

<img src="https://raw.githubusercontent.com/24Skater/.github/main/profile/assets/footer.svg" alt="Built by volunteers, for volunteers. Maintained with care for the churches that depend on it." width="100%" />
