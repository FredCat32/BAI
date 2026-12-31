# CLAUDE.md

Guidance for AI coding assistants (Claude Code, Warp/Oz) working in this repository. `WARP.md` is a symlink to this file.

## Project Overview

BerksAI is the marketing website for a small AI training and consulting business based in Oley, PA, serving Berks County and Eastern Pennsylvania.

**Positioning (keep copy consistent with this):**
The umbrella message is "Get real results from AI, measured on your own work": find where AI pays off, prove it with before-and-after numbers, and only train or build what earns it. Two entry points; the homepage leads with the first, but both are real offers and neither is being dropped:
1. **Quoting and workflow automation** (current outreach focus) for distributors, supply houses, contractors, and manufacturers: turn customer emails and documents into a draft quote or order (parts list, pricing from the customer's own price list, stock check, approved substitutions) that a person reviews and approves. A person always has the final approval. Local, on-site, done-for-you tone (not enterprise-software tone).
2. **On-site AI prompt training**, with an emphasis on ROI from tools clients already pay for ("protect your AI investment"). Also the lighter entry point for businesses with no quoting problem or that aren't ready for a pilot.
Homepage order: hero, quoting pilot steps, what happens to your data, on-site training, how we measure, tools, services. Revisit the order after about 60 days based on which offer produces conversations and pilots.
Supporting services: AI strategy and ROI assessment, machine learning on client data, custom assistants, document processing, data/systems integration, leadership workshops, ongoing support.

Tools the business trains on and supports: Microsoft Copilot, ChatGPT, Claude and Claude Cowork, Google Gemini, Grok, GitHub Copilot, Perplexity.

**Content rules:**
- Do not invent statistics, client results, testimonials, or client types. Anything quantitative must have a real source.
- Do not volunteer that the business is new or has no clients or case studies yet. Lead with Matthew's AI engineering background (U.S. Navy, Marine Corps, Philadelphia-area pharma). Illustrative examples are labeled as examples.
- Keep the tone professional: no profanity.
- n8n and Activepieces are retired. Do not reference them.
- Pricing is not published on the site.
- Engagements are a free opening conversation, then a free pilot (a test). Agree on scope, baseline, and what counts as success before it starts. Payment comes if the client keeps using it on an ongoing basis; the pilot itself is not charged. Do not write "paid pilot" in site copy. For quoting, the free first step is a draft from one past request (about 48 hours); the pilot adds pricing and stock matching using the customer's own data. Training engagements follow the same measured arc: look at current AI use, baseline a few real tasks, train on those tasks, re-measure, recommend a next step.

## Development Commands

```bash
npm run dev       # Vite dev server on http://localhost:5173
npm run build     # Production build to dist/
npm run preview   # Preview the production build
npm run lint      # ESLint
```

The chatbot backend scripts (`npm run dev:server`, `npm run dev:all`) still exist but the chatbot is not currently shown on the site. See `CHATBOT-README.md`.

## Hosting and Deployment

- Hosted on **Vercel**. The `berksai.com` and `www.berksai.com` domains are attached to the Vercel project; DNS is managed at Namecheap.
- Pushing to `main` on GitHub (`FredCat32/BAI`) triggers a production deploy automatically.
- `vercel.json` sets `cleanUrls`, holds permanent redirects for retitled blog posts, and sets long-term cache headers for `/assets/*`.
- The old DigitalOcean droplet is gone. `deploy.sh`, `server-setup.sh`, and `nginx-config.conf` are legacy and unused.
- Email is Google Workspace (@berksai.com). Do not remove the MX, SPF, DKIM, DMARC, SendGrid, or Google verification DNS records.

See `DEPLOYMENT.md` for details.

## Architecture

React 18 single-page app, Vite 4, React Router 6, `react-helmet-async` for per-page meta tags (the app is wrapped in `HelmetProvider` in `src/main.jsx`).

### Routes (`src/App.jsx`)
- `/` Home
- `/about` About
- `/tech` Tools we train on and support
- `/contact` Contact (email and phone buttons; all "book a consultation" CTAs link here. A hosted form is planned, see ACTION-PLAN.md)
- `/blog` and `/blog/:postId` Blog index and posts (post components live in `src/pages/blog/posts/`)
- `/ai-training-reading-pa`, `/ai-training-lancaster-pa`, `/ai-training-kutztown-pa` Service-area pages, one shared component (`src/pages/locations/LocationPage.jsx`) fed by `src/pages/locations/locations.js`. Each location needs genuinely local copy; never clone a page and swap the town name (doorway-page penalty).

### Prerendering
`npm run build` builds the client, then an SSR bundle of `src/entry-server.jsx`, then runs `scripts/prerender.mjs`, which renders every route to static HTML with its Helmet title, meta, and canonical. Output follows Vercel `cleanUrls` (`/about` is served from `dist/about.html`); `dist/404.html` is the prerendered not-found page, which Vercel serves with a 404 status for unknown paths. `src/main.jsx` hydrates prerendered HTML. The route list lives in `entry-server.jsx` and picks up blog posts and locations automatically; any other new top-level page must be added there. Avoid touching `window`/`document` during render, since pages render in Node at build time.

### Components
- `src/components/Header.jsx` responsive header and nav
- `src/components/BlogAuthor.jsx` author box used in blog posts
- `src/components/ChatbotWidget/` chatbot UI (currently not rendered; see below)

### Styling
Each page or component has a co-located CSS file. Theme variables live in `src/index.css`:

- Palette: off-white background (`--color-bg`), deeper cream for alternating sections (`--color-bg-alt`), lighter card surface (`--color-surface`), warm near-black text (`--color-ink`), muted body text (`--color-muted`), warm borders (`--color-border`), and the logo red as the single accent (`--color-accent`).
- Headings use a serif stack (Georgia); body uses the system sans stack.
- Legacy variable names (`--color-black`, `--color-white`, `--color-gray`, `--color-gray-light`, `--color-red`) are aliased to the new palette so older CSS keeps working. Prefer the new names in new code. The aliases are inverted from their names: `--color-black` is the light background and `--color-white` is the dark text.
- The header logo uses `mix-blend-mode: multiply` so its white background disappears on the off-white header.

Avoid generic AI-site styling (gradient text, glows, emoji icons, dark blue/purple themes).

### Public assets
`public/` holds `logo.webp`/`logo.png`, `headshot.webp` (800x1200 portrait, About page) and `headshot-square.webp` (240x240 face crop, blog author box), `about-image.webp`/`.jpg`, `robots.txt`, and `sitemap.xml`. Use the WebP files in code and include `width`/`height` on images. `og-image.jpg` (1200x630, used for social previews) is generated from `design/og-image.svg`: render the SVG centered on a square canvas with `qlmanage`, center-crop to 1200x630 with `sips`, and export as JPEG. Favicons are a square red "B" mark (`favicon.svg` is the source; `favicon.ico`, `favicon-48.png`, `favicon-96.png`, `icon-192.png`, `icon-512.png`, and `apple-touch-icon.png` are generated from it). Do not use the wide `logo.png` as a favicon; Google needs a square icon.

### SEO
- Per-page title, description, and canonical via `Helmet` in each page component; prerendering writes them into each page's static HTML.
- Update `public/sitemap.xml` whenever a page or blog post is added.
- `index.html` contains the Organization/ProfessionalService JSON-LD. It must NOT contain a static canonical, meta description, or og:url: those would apply to every route in the raw HTML and make Google treat every page as a duplicate of the homepage. Per-page values come from Helmet only.
- Hosting redirects one host to the other (check Vercel Domains). Sitemap, canonicals, schema, and robots all use `https://berksai.com` (no www), so Vercel must be set to serve the apex directly and redirect www to it.

## Chatbot (currently disabled)

A Claude-powered chatbot exists (`server/` Express backend plus `src/components/ChatbotWidget/`) but is not mounted in `App.jsx` and the backend is not deployed, because its in-memory rate limiting and budget tracking do not work on Vercel serverless functions. Re-enabling it means moving the backend to serverless functions with external state (for example Vercel KV/Redis) or hosting it separately. Details in `CHATBOT-README.md`.

## Other docs

- `DEPLOYMENT.md` Vercel and DNS setup
- `CHATBOT-README.md` chatbot design and how to bring it back
- `ACTION-PLAN.md` and `FULL-AUDIT-REPORT.md` March 2026 SEO audit and task list, with status notes at the top
