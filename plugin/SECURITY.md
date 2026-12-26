# Security notes — Shorts SEO Studio

- The plugin bundle is Markdown, JSON, text, and PNG only. It has no scripts, hooks, MCP
  servers, binaries, or symlinks, and requests only the read tools `Read`, `Grep`, `Glob`,
  and `LS`.
- No network access, no telemetry, no accounts, no credentials. The plugin never reads
  environment variables, tokens, or dotfiles.
- The only files written are the report path the user asks for and, for the batch command,
  the metadata JSON files under the chosen output folder.
- Path rules: the skill never follows a symlink out of the chosen folder, skips files over
  256 KiB, and does not write outside the project unless the user gives an explicit path.
- Test fixtures in the repository use invented values only.

## Reporting

Report a security concern through GitHub issues at
https://github.com/lsszz210/shorts-seo-studio/issues or privately to the repository owner.
