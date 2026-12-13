# Contributing

## Before you start

- Read the README and relevant project documentation.
- Check existing issues and pull requests before starting substantial work.
- For significant changes, open an issue or discussion first.
- Never commit credentials, secrets, customer data, or private keys.

## Development process

1. Update your local default branch.
2. Create a descriptive branch using `type/short-description`.
3. Make focused changes.
4. Add or update tests where appropriate.
5. Run the project's documented lint, test, and build commands.
6. Commit using Conventional Commits.
7. Open a pull request and complete the pull request template.

## Commit format

`type(scope): short description`

Common types: `feat`, `fix`, `docs`, `style`, `refactor`, `perf`, `test`, `build`, `ci`, `chore`, `revert`.

## Pull requests

- Keep changes focused and reasonably sized.
- Explain the problem, solution, and testing.
- Identify breaking changes, migrations, configuration changes, and deployment risks.
- Respond to review feedback.
- Ensure required checks pass before merging.

## Quality expectations

- Prefer clear, maintainable code over clever or unnecessarily complex solutions.
- Follow the conventions already established by the project.
- Avoid unrelated changes and generated-file noise.
- Update documentation when behaviour or setup changes.
- Consider security, accessibility, performance, and backwards compatibility.

## Adding a design system

1. Create `BrandName/` with the structure shown in the [README](./README.md#structure).
2. Define all values in `tokens.json` first (see `Carbon/`), run `python3 scripts/build-tokens.py`, then reference them with `var()`.
3. Link stylesheets in `index.html` in this order: `tokens.css`, `typography.css`, `animations.css`, `components.css`.
4. Add a row to the README table.
5. Attach light and dark screenshots of `index.html` to the pull request.

### Standards

- No frameworks or build step. Prefer system fonts and no external assets.
- Light and dark mode via `prefers-color-scheme`.
- Responsive, with breakpoints at 768px and 1024px.
- Semantic HTML, visible focus states and sufficient contrast.
- Respect `prefers-reduced-motion`.
- No logo image files or other copyrighted brand assets.
