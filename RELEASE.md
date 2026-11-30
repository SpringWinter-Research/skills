# Releases and distribution

Version 0.1.0 uses Apache-2.0. This repository is the public distribution target;
maintainers synchronize reviewed allowlisted source rather than mirror a repository.

1. Review the exact exported inventory, scan for secrets/private source, and validate
   the skill and both manifests. Run strict Claude plugin and marketplace validation.
2. Keep VERSION, plugin manifests, marketplace entry, and CHANGELOG versions aligned.
   Use Semantic Versioning. Never reuse or force-move a published tag.
3. Test installation using public resources in isolated client configurations.
   Record actual clients and results. Do not invoke paid model evals without approval.
4. Build an archive with `python3 package.py /tmp/springwinter-skills.tgz` or use the
   maintainer's controlled release workflow. Include LICENSE and exact inventories.
5. Publish only reviewed package files and versioned artifacts. Reconcile public
   contributions first. Never overwrite an unknown tree or force-push history.
6. Verify anonymous clone/download and skill parity after release. GitHub distribution
   is distinct from approval in any provider's official directory.

Official submission paths:

- [OpenAI submission](https://developers.openai.com/plugins/deploy/submission):
  verified publishing identity, package ZIP, metadata/skill checks and portal review.
  A skills-only package does not need an invented MCP service. Owner identity,
  terms acceptance and final submission need separate approval.
- [Anthropic publication](https://code.claude.com/docs/en/plugins/publish): a public
  GitHub marketplace is directly installable; Anthropic's directory is a separate
  owner-operated submission with its current account/plan requirements.
- [Cursor skills](https://cursor.com/docs/skills): project skill installation follows
  the official file-discovery mechanism. No directory approval is claimed.

See CHANGELOG for released behavior and README for updating/uninstalling. Local
package validation does not establish real AWS deployment, provider endorsement,
or autonomous application correctness.
