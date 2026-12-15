## Agent skills

### Issue tracker

Issues and specs live as markdown files under `.scratch/<feature-slug>/`:

- The spec is `.scratch/<feature-slug>/spec.md`.
- Implementation issues go one file per ticket at `.scratch/<feature-slug>/issues/<NN>-<slug>.md`, numbered from `01`.
- Each file has a `Status:` line near the top.
- Comments and history are appended under a `## Comments` heading.

Same convention as `tfg.epsapps` (see its `docs/agents/issue-tracker.md`).

### Consumers

`eps_commons` is used by tfg, avaluacio, vertical, vigila, mass_mailer and votacions. A change here reaches each app only after it runs `uv lock --upgrade-package eps-commons` and rebuilds its image.
