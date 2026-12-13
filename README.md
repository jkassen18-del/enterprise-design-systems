# Enterprise Design Systems

A collective repository of enterprise design systems: brand-faithful recreations of each brand's visual identity and component language.

Every system is HTML and CSS with no frameworks and no build step. Open `index.html` and it works.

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
