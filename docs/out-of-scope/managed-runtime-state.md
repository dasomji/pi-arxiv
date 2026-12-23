# Repository-managed runtime state

Decider: Daniel.

Runtime logins, keys, configuration and generated content belong to the user. Repository-managed Phase linkage and product-storage migration do not apply to that user-owned state: this in-process extension uses the user's selected library rather than owning a hosted application's credentials or storage (`extensions/index.ts#configureLibrary`, `extensions/index.ts#saveMarkdown`).

The checked-in developer/CI tooling requires no Daniel-owned secrets. Publishing uses npm OIDC trusted publishing without a stored npm token (`.github/workflows/publish.yml#publish`, `.github/workflows/publish.yml#permissions`), so it needs no Phase linkage.

For isolated development and library placement, follow [development](../agents/development.md#development).
