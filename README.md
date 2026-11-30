# Deploy into your own AWS account using your coding agent

Build with Codex, Claude Code, Cursor, or another compatible coding agent.
SpringWinter helps inspect, plan, deploy, verify, and operate supported apps in
an AWS account you own. Supported resources include container web applications,
APIs, static websites, PostgreSQL/MySQL, Valkey caches, S3 storage, and workers.
Compatibility depends on the application and current API, not its framework name.

**Version:** 0.1.0 · **License:** [Apache-2.0](LICENSE).
[Source](https://github.com/SpringWinter-Research/skills) ·
[Versioned release](https://github.com/SpringWinter-Research/skills/releases/tag/v0.1.0) ·
[Application templates](https://github.com/SpringWinter-Research/templates).
This is a self-hosted GitHub marketplace, not an approved official directory listing.
Installation collects no credentials and provisions no infrastructure.

## Codex

Use a current Codex client with plugin marketplace support. In your terminal:

```sh
codex plugin marketplace add SpringWinter-Research/skills --ref v0.1.0
codex plugin add springwinter@springwinter
```

Restart the client if needed. Ask: `Use $springwinter to inspect this repository
and propose a deployment. Do not create resources yet.`

For an updated release, register the same repository with its reviewed new tag,
remove the old installation with `codex plugin remove springwinter@springwinter`,
and run `codex plugin add springwinter@springwinter` again. A pinned tag stays on
that release. For a main-tracking catalog, omit `--ref` and refresh with
`codex plugin marketplace upgrade springwinter` before reinstalling.
Uninstall with `codex plugin remove springwinter@springwinter`; remove the catalog
with `codex plugin marketplace remove springwinter` if no longer needed.

## Claude Code

In your terminal:

```sh
claude plugin marketplace add SpringWinter-Research/skills
claude plugin install springwinter@springwinter
```

Invoke `/springwinter:springwinter` in a new session. Update the catalog with
`claude plugin marketplace update springwinter`, then run
`claude plugin update springwinter@springwinter`. Restart to load updates.
Uninstall with `claude plugin uninstall springwinter@springwinter`.
For a reviewed local checkout, `claude --plugin-dir ./skills/plugins/springwinter`
loads the plugin for that session without a persistent marketplace installation.

## Cursor and standalone Agent Skills

Clone the public repository and review the skill before installing:

```sh
git clone --branch v0.1.0 --depth 1 https://github.com/SpringWinter-Research/skills.git
mkdir -p .cursor/skills/springwinter
cp skills/plugins/springwinter/skills/springwinter/SKILL.md .cursor/skills/springwinter/SKILL.md
```

Cursor discovers project skills under `.cursor/skills`; invoke `/springwinter`
from Agent chat. For Codex standalone skills use `.agents/skills/springwinter/`.
For Claude standalone skills use `.claude/skills/springwinter/` and `/springwinter`.
Other clients need their documented Agent Skills directory. Copy the LICENSE
with redistributed copies. Update by reviewing/copying a newer tagged file;
uninstall by removing only that installed skill directory. Native Cursor
runtime installation is not claimed by these portable-file instructions.

## Manual deployment without installing

Give your agent the [deployment playbook](https://springwinter.dev/agents/api.md)
and [public OpenAPI JSON](https://springwinter.dev/api/openapi.json), or copy the
prompt on the [Codex](https://springwinter.dev/agents/codex),
[Claude Code](https://springwinter.dev/agents/claude-code), or
[Cursor](https://springwinter.dev/agents/cursor) guide. It uses the same workflow.

Example prompts:

> Deploy this application into my AWS account using SpringWinter.

> Inspect this repository and propose a production deployment with a cost estimate. Do not create resources yet.

> Deploy my frontend, backend, and PostgreSQL database into my own AWS account.

> Diagnose my failed SpringWinter deployment. Start with read-only inspection.

## First deployment and authentication

1. Inspect the repository and fetch the current public contract.
2. [Create an account](https://springwinter.dev/auth), complete email verification,
   and connect AWS. You review and launch your own connection CloudFormation stack;
   SpringWinter independently verifies role access. Permission restrictions need
   the account owner's action; installation cannot bypass them.
3. Authorize the GitHub App and intended repository for GitHub builds. Supported
   public-image web servers follow the source requirements in the current API.
4. Create an API token in Settings → API tokens. Set `SPRINGWINTER_TOKEN` privately
   in the local agent environment. Existing `SPRINGWINTER_API_TOKEN` also works.
   Never paste token values into chat, commit them, or put them into prompts.
5. Review resources, immutable Region, sizes, persistence, build/start commands,
   migrations, public access, AWS estimates, and verification steps. Approve the
   concrete plan before infrastructure changes.
6. Monitor the returned workflows and verify a representative application action.
   A create response or successful workflow alone is not a healthy application.

## Pricing, limitations, and troubleshooting

[SpringWinter platform fees](https://springwinter.dev/pricing) and your AWS bill
are separate. Check regional compute, load balancing, database/storage/backups,
builds, traffic, and requests. No fixed savings or spending cap is promised.
Task disks are temporary. S3 needs an application adapter. Valkey needs compatible
TLS/cluster clients. Private registries, arbitrary Compose ingestion, shared
persistent task disks, and GPU launch availability must not be assumed supported.
Workers have no public URL. Hosting preferences always take precedence.

A 401 needs a valid local token. A 403 needs diagnosis of the permission boundary.
A 422 needs the exact schema and error, not guessed request bodies. After a timeout,
inspect resources and workflows before retrying. Missing repository access needs
GitHub App permission. Stop mutations if the contract or material cost/compatibility
information is unavailable. Plugin commands missing from an older client require
updating that client or using the standalone/manual fallback.

## Documentation and contribution

[Product](https://springwinter.dev) · [Documentation](https://docs.springwinter.dev) ·
[Playbook](https://springwinter.dev/agents/api.md) ·
[OpenAPI](https://springwinter.dev/api/openapi.json) ·
[Releases](https://github.com/SpringWinter-Research/skills/releases) ·
[Contribution](CONTRIBUTING.md) · [Security](SECURITY.md) · [Release process](RELEASE.md).

Formats reviewed 2026-11-30 against [Agent Skills](https://agentskills.io/specification),
[OpenAI plugins](https://developers.openai.com/plugins/build/plugins),
[Claude marketplaces](https://code.claude.com/docs/en/plugins/create-marketplace), and
[Cursor skills](https://cursor.com/docs/skills). No endorsement is implied.
