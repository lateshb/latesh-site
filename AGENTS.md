# Notes for AI agents working on lateshbayad.com

Read this before you change anything on the site or in this repo. It records how the site is built, why it's built that way, and the mistakes already made once so you don't repeat them.

## The one rule: build it so Latesh can edit it himself

Latesh edits the site in the WordPress block editor. Everything you build has to look right **in the editor**, and he has to be able to change colours, fonts, sizes and spacing **from the editor sidebar or Styles**, without code.

So:

- Use **core blocks only**: Group, Columns, Grid (group with grid layout), Image, Heading, Paragraph, Buttons, Navigation, Query Loop, Search, Categories, Site Title, Template Part.
- Put every visual choice in **block attributes that use the presets** (colour, font size, font family, spacing, border). Example: `backgroundColor:"accent-3"`, `fontSize:"large"`, `padding: var:preset|spacing|80`.
- **No custom CSS classes for layout or styling.** The only allowed classes are the four utilities listed under "Additional CSS" below.
- Don't hard-code hex colours or pixel font sizes inside blocks. Use the palette and size presets so a change in Styles updates the whole site.

### Why this rule exists (what went wrong before)

The first version (now in `legacy/css-version/`) used custom classes like `.lb-hero`, `.lb-p2`, plus about 19 KB of CSS scoped to `.lb-site`. The live site looked right, but:

1. In the editor the page was squeezed into WordPress's 645 px default column, so the big heading wrapped one word per line, and nothing looked like the live site.
2. Every design change needed code. Latesh said: "I want to be able to change style on the go rather than looking at the code."

The current version replaces all of that with native block settings. The CSS is down to about 1 KB.

## Stack and live setup

- WordPress 7.2, theme **Twenty Twenty-Five** (TT5), unmodified. All customisation lives in the database (global styles, templates, parts, pages), not in theme files.
- Plugins still active: Elementor, Elementor Pro, ElementsKit Lite (no longer used by any page; waiting for Latesh to deactivate them, then they can be deleted with his OK), Rank Math SEO, WP Armour, Easy MCP AI (the connector).
- Connector: Easy MCP AI ("Wordpress_Lateshb" in Claude). See "Working through the connector" below.

### What's where on WordPress

| Thing | WordPress ID / slug | File in this repo |
|---|---|---|
| Homepage (front page) | page 208, slug `home`, template `lb-landing` | `wordpress/pages/home.html` |
| Blog (posts page) | page 33, `/blog/`, uses the `home` template | `wordpress/templates/home.html` |
| Privacy policy | page 3, template `lb-page` | `wordpress/pages/privacy-policy.html` |
| Terms of use | page 210, slug `terms`, template `lb-page` | `wordpress/pages/terms.html` |
| Header | template part `twentytwentyfive//lb-header` | `wordpress/parts/lb-header.html` |
| Footer | template part `twentytwentyfive//lb-footer` | `wordpress/parts/lb-footer.html` |
| Templates | `twentytwentyfive//{home,archive,search,single,page,404,lb-landing,lb-page}` | `wordpress/templates/*.html` |
| Global styles (palette, fonts, sizes, elements) | global styles post 9 | `wordpress/global-styles.json` |
| Additional CSS | inside global styles `styles.css` | `wordpress/additional.css` |
| Images | media 176 to 202 | `wordpress/media.json` (key → ID and URL) |
| Post excerpts | the 9 posts | `wordpress/excerpts.json` |

Settings › Reading: "A static page", homepage 208, posts page 33. In the trash (restorable): old Elementor home (11), an unused blog draft (209), Sample Page (2). The custom template `lb-blog` is unused.

## Design tokens

Colours reuse TT5's palette slugs so the whole theme picks them up. The names are what Latesh sees in the editor.

| Slug | Name | Hex | Used for |
|---|---|---|---|
| `base` | Leaf | #EEF1DF | page background |
| `contrast` | Ink | #14291F | text, borders, buttons |
| `accent-1` | Butter | #F2CE7B | highlighted card, buttons on green |
| `accent-2` | Pink | #A3245A | link hover, focus outline, button hover |
| `accent-3` | Forest | #1C4835 | dark sections (store, contact), lead lines |
| `accent-4` | Walnut | #8A4F1D | dates |
| `accent-5` | Paper | #FFFDF4 | journey section, text on green |
| `accent-6` | Faint line | color-mix | TT5 default, kept |
| `wood` (custom) | Wood | #CF8440 | the wooden table strip, shelf lines |

All text and background pairs above were contrast-checked (lowest 6.18:1).

Fonts (served from jsDelivr, pinned to commit `4c12824` of this repo, because WordPress refuses `.woff2` uploads):
- **Platypi** (headings, site title, website names) → `fontFamily:"platypi"`
- **Ysabeau Office** 400/600/700 (body) → `fontFamily:"ysabeau-office"`

Font sizes: `small` 1.0625rem, `medium` 1.1875rem (body), `large` 1.375rem (lead lines), `x-large` 1.5 to 2.125rem (h3), `xx-large` 2 to 3.25rem (h2), `huge` 2.5 to 4.75rem (h1). Larger ones are fluid.

Spacing: TT5's presets `20` (10px), `30` (20px), `40` (30px), `50` to `80` (fluid, up to 140px). Sections use `80` top and bottom.

Layout: content width 47rem (articles), wide width 80rem (sections).

Elements set in Styles: headings (Platypi 500, line height 1.1), h1/h2/h3 sizes, links (current colour, underlined, pink on hover), buttons (Ink, 3px border, 4px radius, pink on hover), captions. The outline button style is set under blocks › Button › Outline.

## How a section is built

Every top-level block on the homepage is a section like this:

```
Group  tagName section, align full, layout constrained,
       margin top 0 and bottom 0, padding top/bottom spacing 80,
       optional anchor (projects, websites, journey, contact),
       optional backgroundColor/textColor and link colour
  └ Columns align wide (or Group align wide, or Grid group align wide)
```

Things to get right:

- **Margin top 0 on every section.** Otherwise the post content's block gap leaves a stripe of page colour between coloured sections.
- The homepage template `lb-landing` is: header part, then `main` group (constrained, no margin or padding), then Post Content `align full, layout constrained`, then footer part. Full-width sections need that, or they don't reach the edges.
- The wood "table" is an empty full-width Group, `backgroundColor:"wood"`, 3px Ink top border, min height 52px, class `lb-grain` (the grain lines).
- Screenshots use the image block's border (3px Ink, 4px radius) and a custom link.
- The hero photo's rounded corner is the image block's own border radius (top left 160px).
- The journey "shelf" under each drawing is a flex Group around the image with a 12px Wood bottom border. The image block can't set one side's border, so the group does it.
- Website cards and journey steps are Grid groups (minimum column width 20rem and 14rem), so they reflow on their own.
- Columns stack on phones automatically. Decorative drawings that would look odd when stacked get the class `lb-hide-mobile`.

## Additional CSS (the only code)

Kept in Styles › Additional CSS (`wordpress/additional.css`), about 1 KB:

- smooth scrolling for the in-page links (off with reduced motion)
- link underline thickness and offset
- the pink focus outline for keyboard users
- `.lb-grain`: wood-grain lines on the table strip
- `.lb-hide-mobile`: hides decorative drawings under 782px
- Search input and Categories dropdown: square corners, 3px border, 48px tall (TT5 makes the search a rounded "pill" and leaves the dropdown as a tiny browser default)

Don't add more unless there's truly no block setting for it. If you must, give it a small, named utility class and add it here.

## Workflow for changes

1. **Read what's live first.** Latesh edits in WordPress. Before you overwrite a page or template, read the live version (`wp_get_page`, `wp_get_template`) and keep his edits. When updating a page, pass `expected_content_sha256` from your read so you can't overwrite an edit made in between.
2. Generate markup with WordPress's own block library, not by hand: `tools/native.cjs` builds every page, part and template with `createBlock()` + `serialize()`, so the markup matches exactly what the editor saves.
   ```
   cd tools && npm install && node native.cjs      # writes ../build/
   node validate-blocks.cjs ../build/*.html        # must say "invalid 0"
   ```
   If Latesh has edited the homepage in WordPress since, change the live markup instead of regenerating, or update `native.cjs` to match his edits first.
3. Push with the connector: `wp_update_page` / `wp_update_template` (type `template_part` for header/footer). Long content can be sent as `sha256:<hash>:<absolute path>`.
4. Check the live site in a browser at desktop (1440px) and phone (about 375 to 500px) width: homepage, blog, an article, a category, search, the 404 page, and the mobile menu. Full-page screenshots show lazy-loaded images as empty boxes. Jump to anchors and take viewport shots instead.
5. Copy the final markup back into this repo and commit.

## Working through the connector (Easy MCP AI)

- `wp_update_global_styles` with `merge:true` merges settings and styles, **but `styles.css` is replaced as a whole**. Always send the full Additional CSS.
- Some writes may return "APPROVAL REQUIRED" with a link Latesh must open while logged in. Give him the link, wait, then repeat the identical call.
- Tools switched off on this site at the time of writing: `wp_deactivate_plugin`, plugin install/delete, `wp_rest_delete`, theme-file editing. `wp_update_site_settings` was switched on. With it on, `wp_rest_write` to `/wp/v2/settings` works for the front page settings.
- Ask before anything visitors can see, and before deleting. Latesh's standing rules: show a preview first, build drafts, ask before changing header, footer, styles, homepage or theme, and keep Elementor until the new site is checked on mobile.
- WordPress refuses `.svg` and `.woff2` uploads. Drawings are uploaded as 2x PNG. Fonts load from jsDelivr.
- The sandbox shell can't reach lateshbayad.com or jsDelivr. Upload media with `wp_upload_media_from_url` from `raw.githubusercontent.com` after pushing the file to this repo. Use the remote browser to look at the live site.
- Saving a page through the API can re-serialise block comments (JSON spacing). The byte count changes but the content doesn't.

## Writing rules for this site

- Plain, natural, spoken-style wording. No buzzwords ("seamless", "leverage", "cutting-edge"), no em dashes, no "Let's dive in" style lines.
- No personal information beyond what's on the site now. Contact is contact@lateshbayad.com.
- Freelance work is in the past tense ("I did website design and SEO as a freelancer...").
- Facts used on the site: IIM Lucknow MBA, Batch of 2027; summer 2026 internship at Reliance Industries (Jio Home partner portal); built and scaled Antivirus Bazaar from 2021 (past 1,000 orders a year); freelance websites and SEO, including under Growth Samurai Studio (2024 to 2025). Keep the "How I got here" order: freelancing in school → Antivirus Bazaar → Growth Samurai Studio → IIM Lucknow → Reliance → exploring AI now.
- Projects: Assessment Intelligence (live site + GitHub), AI calling agent for real estate channel partners (built solo, no live site, so it uses a drawing), "When AI does the grocery shopping" (qcom-agent-shopping), Campus venue booking (team of 18, code link is lateshb/venuemanagementsystem, live app is paused, so it uses drawings).
- Don't invent numbers, testimonials or claims. Blog posts are Latesh's own text. Never edit their body, only excerpts and categories if asked.

## Repo layout

| Path | What |
|---|---|
| `wordpress/` | Exactly what's live: pages, parts, templates, global styles, additional CSS, media map, excerpts |
| `tools/native.cjs` | Builds all block markup from the block library |
| `tools/validate-blocks.cjs` | Runs WordPress's block parser over files; must report `invalid 0` |
| `tools/art.py`, `tools/prep.py` | Drew the SVG illustrations and cropped the screenshots |
| `assets/` | Photo, screenshots, drawings (SVG + PNG), fonts with licences |
| `legacy/css-version/` | The first, CSS-class version and its preview. Kept for reference only. Don't use its approach. |
