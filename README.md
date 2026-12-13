# Enterprise Design Systems

A collective repository of enterprise design systems: brand-faithful recreations of each brand's visual identity and component language.

Every system is HTML and CSS with no frameworks and no build step. Open `index.html` and it works.

## What's inside

| Brand | Aesthetic |
|---|---|
| [AMD](./AMD/) | amd.com: dark-first, AMD Red, sub-brands (Ryzen/EPYC/Radeon/Instinct) |
| [Atlassian](./Atlassian/) | Atlassian Sans, compact Jira-style project navigation, blue actions and status lozenges |
| [Apple](./Apple/) | apple.com and iOS 18: SF Pro, frosted glass, neutral palette |
| [Carbon (IBM)](./Carbon/) | IBM Plex, productive 14px type, square geometry, Carbon blue and structured data tables |
| [Cloudscape (AWS)](./Cloudscape/) | AWS console app layout, side navigation, Open Sans, rounded controls and resource tables |
| [Claude](./Claude/) | claude.ai: warm neutrals, conversation UI, coral |
| [GitHub Primer](./GitHubPrimer/) | GitHub repository UI, bordered surfaces, green primary action and product navigation |
| [Google](./Google/) | Material You (M3): dynamic color, tonal palettes |
| [Intel](./Intel/) | intel.com: light-first, Intel Blue, enterprise precision |
| [Lightning (Salesforce)](./Lightning/) | Classic Lightning Blue / SLDS 1 record pages, utility bar, highlights panel and related lists |
| [Linear](./Linear/) | linear.app: dark-first, developer-minimal, purple |
| [Liqid](./Liqid/) | liqid.com: composable infrastructure, rack diagrams, metrics |
| [Microsoft](./Microsoft/) | Fluent Design 2: Acrylic/Mica, Windows 11 depth |
| [NVIDIA](./NVIDIA/) | nvidia.com: dark-first, NVIDIA green, GPU cards |
| [Nike](./Nike/) | nike.com: kinetic, sharp, dark-first, volt accent |
| [Notion](./Notion/) | notion.so: content-first, warm off-white, block editor |
| [Steve Scargall](./SteveScargall/) | Personal brand: blog cards, code blocks, author bio |
| [Stripe](./Stripe/) | stripe.com: light-first, financial precision, blurple |
| [Uber Base](./UberBase/) | Uber Move typography, monochrome actions, generous spacing and rounded controls |
| [Vercel](./Vercel/) | vercel.com: pure black, minimal, developer-focused |

**Version note:** `Lightning/` models the classic SLDS 1 / Lightning Blue visual language. Salesforce SLDS 2 defaults to the Salesforce Cosmos theme and uses a different styling-hook architecture; this folder is not an SLDS 2 implementation.

## Structure

```
BrandName/
├── index.html          Showcase and component gallery
├── tokens.json         Token source, where present (generates tokens.css)
├── tokens.css          Design tokens (colors, spacing, radius, motion)
├── typography.css      Type scale and font rules
├── components.css      Component styles
├── animations.css      Keyframes and transitions
├── prompt.md           Generation prompt (where available)
└── components/
    ├── buttons.html
    ├── cards.html
    ├── forms.html
    ├── navigation.html
    └── modals.html
```

## Viewing locally

```bash
git clone https://github.com/jkassen18-del/enterprise-design-systems.git
cd enterprise-design-systems
python3 -m http.server 8080
```

Then open <http://localhost:8080/Apple/>.

## Tokens

Systems with a `tokens.json` file generate `tokens.css` from it. Edit the JSON, then run:

```bash
python3 scripts/build-tokens.py          # regenerate
python3 scripts/build-tokens.py --check  # stale files and contrast
```

## Contributing

See [CONTRIBUTING.md](./CONTRIBUTING.md).

## Credits and license

The initial 14 systems are copied from [sscargal/ClaudeDesignSystems](https://github.com/sscargal/ClaudeDesignSystems) (commit `1127bb8`) by [Steve Scargall](https://stevescargall.com), under the [MIT License](./LICENSE.md). Atlassian, Carbon, Cloudscape, GitHub Primer, Lightning and Uber Base were written for this repository.

Brand names and trademarks belong to their owners. These recreations are reference implementations, not official or endorsed design systems.

## Repository template

This repository was created from a language-agnostic repository template. Its conventions apply to all changes.

A collective repository of enterprise design systems: brand-faithful recreations of each brand's visual identity and component language.

Every system is HTML and CSS with no frameworks and no build step. Open `index.html` and it works.

### Quick start

1. Create a repository from this template using **Use this template** in GitHub.
2. Choose a repository name and visibility.
3. Update this README with the application's purpose, stack, setup, and run instructions.
4. Open `.github/dependabot.yml` and enable only the package ecosystems used by this project.
5. Add the correct language-specific build, test, lint, and security workflows.
6. Configure repository rulesets / branch protection (see [Repository settings checklist](#repository-settings-checklist)).
7. Add maintainers to `.github/CODEOWNERS` if required.

### Included

| Area | Included baseline |
|---|---|
| Git conventions | Commit message guide and commit template |
| Branches | Naming convention |
| Pull requests | PR template and title validation |
| Issues | Bug report and feature request forms |
| Dependencies | Dependabot configuration |
| CI | Pull request metadata, template validation and reusable parallel test sharding |
| Dependency security | Dependency review on pull requests |
| Security | Security policy and responsible disclosure guidance |
| Ownership | CODEOWNERS starter file |
| Consistency | EditorConfig and Git attributes |

### AI-assisted engineering

The template includes a shared `AGENTS.md`, GitHub Copilot instructions, specialised planner/implementer/reviewer agents, and an Agent Skills-compatible engineering workflow under `.agents/skills/`. The existing `skills/` library remains the specialist procedure catalogue.

- **Planner:** inspect the codebase, surface assumptions, define acceptance criteria and plan verification before non-trivial implementation.
- **Implementer:** follow the approved plan, preserve existing conventions, add tests and report exact validation results.
- **Reviewer:** independently inspect correctness, security, reliability, tests and CI/CD risks before merge.
- **Engineering workflow skill:** reusable inspect → plan → implement → verify → review → report procedure.

Keep always-loaded instructions concise. Put specialised procedures in on-demand skills and file-specific rules in `.github/instructions/`. Do not duplicate large instruction sets across agent files.

### Repository settings checklist

Configure these in **Settings** after creating the repository. Template files cannot enforce repository settings by themselves.

#### Branch protection / rulesets

Protect your default branch (`main` or your chosen default branch):

- Require a pull request before merging.
- Require at least one approval where team size permits.
- Require approval of the most recent reviewable push, if appropriate.
- Require status checks that matter to this project.
- Require conversation resolution.
- Block force pushes and branch deletion.
- Restrict direct pushes to trusted maintainers where practical.
- Do not require signed commits unless your team has configured signing.

For a solo project, use sensible lightweight rules rather than making the repository impossible to maintain.

#### Security settings

- Enable Dependabot alerts and security updates where available.
- Enable secret scanning and push protection where available on your plan.
- Enable the dependency graph.
- Enable private vulnerability reporting if supported and appropriate.
- Review Actions permissions; use read-only `GITHUB_TOKEN` permissions by default.
- Restrict which actions can run if your organisation has an approved-actions policy.

#### GitHub Actions settings

- Set the default `GITHUB_TOKEN` permission to read-only.
- Allow GitHub Actions to create pull requests only if a workflow genuinely needs it.
- Use protected GitHub Environments for staging and production.
- Store credentials in GitHub Secrets or, preferably for supported cloud providers, use OIDC.
- Pin third-party Actions to verified full commit SHAs for high-assurance repositories.

See [CI/CD Blueprint](docs/ci-cd-blueprint.md) for pipeline stages and artifact promotion, and [Test Sharding](docs/test-sharding.md) for reusable parallel test execution, balanced planning and runner-efficient concurrency.

### GitHub Free runner strategy

GitHub Free documents up to 20 concurrent standard hosted jobs. That is a ceiling, not a target every workflow should consume. Use matrix parallelism only for useful coverage, cancel superseded PR checks, keep deployment concurrency separate, and monitor included usage. Public repositories receive free standard hosted runner usage; private-repository usage is subject to the account's included allowance and billing rules.

### Commit conventions

Use Conventional Commits:

`type(scope): short description`

Examples:

- `feat(auth): add password reset`
- `fix(api): handle empty response`
- `docs(readme): clarify local setup`
- `test(users): cover invalid email`
- `refactor(database): simplify connection handling`
- `build(deps): update runtime dependencies`
- `ci(actions): restrict workflow permissions`
- `chore(repo): update issue templates`

Common types: `feat`, `fix`, `docs`, `style`, `refactor`, `perf`, `test`, `build`, `ci`, `chore`, `revert`.

Use imperative, concise descriptions. Avoid messages such as `update`, `changes`, or `fixed stuff`.

### Branch naming

Use:

`type/short-description`

Examples:

- `feature/password-reset`
- `fix/login-redirect`
- `docs/api-setup`
- `refactor/user-service`
- `chore/dependency-updates`
- `hotfix/payment-timeout`

Keep branches short, lowercase, and use hyphens. Do not put credentials, customer data, or sensitive information in branch names.

If Linear is used for issues and/or projects

- `feature/lin-123-password-reset`
- `fix/lin-123-login-redirect`
- `docs/lin-123-api-setup`
- `refactor/lin-123-user-service`
- `chore/lin-123-dependency-updates`
- `hotfix/lin-123-payment-timeout`

### Pull request workflow

1. Create a branch from the latest default branch.
2. Make focused changes and commit using the conventions above.
3. Run relevant tests and checks locally.
4. Open a pull request using the template.
5. Explain what changed, why, and how it was tested.
6. Resolve review feedback and ensure required checks pass.
7. Merge using the repository's agreed merge strategy.
8. Delete the branch after merging.

### Adding a project-specific CI workflow

The included workflows deliberately validate repository collaboration and dependency changes without guessing your stack.

Add a project-specific workflow under `.github/workflows/` that runs the actual commands for this repository. For example:

- Node.js: install with the lockfile (`npm ci`), lint, test, build.
- Python: install pinned dependencies, lint/type-check, test.
- .NET: restore, build, test.
- Java: use the project wrapper (`./mvnw` or `./gradlew`), test, package.
- PHP: Composer install, static analysis, tests.

Do not copy a build workflow from another language without checking its runtime, package manager, lockfile, and output paths.

### Releases and versioning

For applications that publish releases, use Semantic Versioning where it fits:

- `MAJOR`: incompatible changes.
- `MINOR`: backward-compatible functionality.
- `PATCH`: backward-compatible fixes.

Document any exceptions for internal applications or products that use a different release model.

### Further documentation

- GitHub Actions: https://docs.github.com/actions
- Dependabot: https://docs.github.com/code-security/dependabot
- Repository rulesets: https://docs.github.com/repositories/configuring-branches-and-merges-in-your-repository
- Conventional Commits: https://www.conventionalcommits.org/
- Semantic Versioning: https://semver.org/
## What's inside

| Brand | Aesthetic |
|---|---|
| [AMD](./AMD/) | amd.com: dark-first, AMD Red, sub-brands (Ryzen/EPYC/Radeon/Instinct) |
| [Apple](./Apple/) | apple.com and iOS 18: SF Pro, frosted glass, neutral palette |
| [Claude](./Claude/) | claude.ai: warm neutrals, conversation UI, coral |
| [Google](./Google/) | Material You (M3): dynamic color, tonal palettes |
| [Intel](./Intel/) | intel.com: light-first, Intel Blue, enterprise precision |
| [Linear](./Linear/) | linear.app: dark-first, developer-minimal, purple |
| [Liqid](./Liqid/) | liqid.com: composable infrastructure, rack diagrams, metrics |
| [Microsoft](./Microsoft/) | Fluent Design 2: Acrylic/Mica, Windows 11 depth |
| [NVIDIA](./NVIDIA/) | nvidia.com: dark-first, NVIDIA green, GPU cards |
| [Nike](./Nike/) | nike.com: kinetic, sharp, dark-first, volt accent |
| [Notion](./Notion/) | notion.so: content-first, warm off-white, block editor |
| [Steve Scargall](./SteveScargall/) | Personal brand: blog cards, code blocks, author bio |
| [Stripe](./Stripe/) | stripe.com: light-first, financial precision, blurple |
| [Vercel](./Vercel/) | vercel.com: pure black, minimal, developer-focused |

## Structure

```
BrandName/
├── index.html          Showcase and component gallery
├── tokens.css          Design tokens (colors, spacing, radius, motion)
├── typography.css      Type scale and font rules
├── components.css      Component styles
├── animations.css      Keyframes and transitions
├── prompt.md           Generation prompt (where available)
└── components/
    ├── buttons.html
    ├── cards.html
    ├── forms.html
    ├── navigation.html
    └── modals.html
```

## Viewing locally

```bash
git clone https://github.com/jkassen18-del/enterprise-design-systems.git
cd enterprise-design-systems
python3 -m http.server 8080
```

Then open <http://localhost:8080/Apple/>.

## Contributing

See [CONTRIBUTING.md](./CONTRIBUTING.md).

## Credits and license

The initial 14 systems are copied from [sscargal/ClaudeDesignSystems](https://github.com/sscargal/ClaudeDesignSystems) (commit `1127bb8`) by [Steve Scargall](https://stevescargall.com), under the [MIT License](./LICENSE.md).

Brand names and trademarks belong to their owners. These recreations are reference implementations, not official or endorsed design systems.
