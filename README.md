# lateshbayad.com

The design and content of [lateshbayad.com](https://lateshbayad.com): a personal portfolio and blog built with default WordPress blocks on the Twenty Twenty-Five theme. Nothing here needs Elementor.

## What's here

| Folder | What it holds |
|---|---|
| `wordpress/pages/` | Block markup for the homepage, privacy policy and terms pages. Paste it into the Code editor of a page, or edit the pages in WordPress. |
| `wordpress/templates/` | Block templates: blog list, single post, archive, search, page, 404, and the `lb-landing` template used by the homepage. |
| `wordpress/parts/` | The `lb-header` and `lb-footer` template parts. |
| `wordpress/styles.css` | The site's styles. Every rule starts with `.lb-site`, so it only affects pages built from these templates. It lives in Site Editor → Styles → Additional CSS. |
| `wordpress/excerpts.json` | The one-line summary shown for each blog post. |
| `assets/` | Photo, project screenshots, drawings (SVG originals and the PNGs used in WordPress) and the two fonts, Platypi and Ysabeau Office (SIL Open Font License). |
| `preview/index.html` | A single-file preview of every page. Open it in a browser. |
| `tools/` | The Python scripts that build the markup, and a checker that runs WordPress's own block parser over it (`node tools/validate-blocks.cjs file.html`). |

## Editing

Most changes are easiest in WordPress itself: text, images and links are ordinary blocks. If you change a page or template there, copy its markup back here (Code editor → copy all) to keep this repo in step.
