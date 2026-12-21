# lateshbayad.com

The design and content of [lateshbayad.com](https://lateshbayad.com): a personal portfolio and blog built with core WordPress blocks on the Twenty Twenty-Five theme. No page builder, almost no custom CSS. Colours, fonts, sizes and spacing are set in Appearance › Editor › Styles and in each block's sidebar, so the site can be edited in WordPress without touching code.

**AI agents:** read [AGENTS.md](AGENTS.md) before changing anything.

## What's here

| Folder | What it holds |
|---|---|
| `wordpress/pages/` | Block markup for the homepage, privacy policy and terms pages |
| `wordpress/templates/` | Blog list, single post, archive, search, page, 404 and the homepage template (`lb-landing`) |
| `wordpress/parts/` | Header and footer |
| `wordpress/global-styles.json` | Palette, fonts, text sizes and element styles, as saved in Styles |
| `wordpress/additional.css` | The small bit of CSS that has no block setting (about 1 KB) |
| `wordpress/media.json`, `excerpts.json` | Media library IDs and the one-line post summaries |
| `assets/` | Photo, screenshots, drawings and the two fonts (Platypi, Ysabeau Office; SIL Open Font License) |
| `tools/` | `native.cjs` builds the markup with WordPress's own block library; `validate-blocks.cjs` checks it |
| `legacy/css-version/` | The first version, built with custom CSS classes. Kept for reference only. |

## Editing

Change text, images, links, colours and spacing in WordPress itself. If you change a page, template or Styles there, copy the markup (Code editor › copy all) or the styles back here to keep the repo in step.
