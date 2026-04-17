---
name: google-search-console-fix
description: Triage and fix indexing, canonical, and crawl issues reported in Google Search Console. Use when the user wants to resolve GSC "Page indexing" errors (duplicate without canonical, soft 404, crawled/discovered-not-indexed, 5xx, redirect chains, excluded by noindex, etc.) on their site.
---

# Google Search Console Fix

Resolve Google Search Console (GSC) indexing issues by mapping reported reasons to concrete root causes in the codebase, fixing them, and verifying.

## When to use

The user mentions Search Console, GSC, indexing errors, "not indexed" pages, canonical problems, soft 404s, or asks why their site isn't ranking. Also applies when the user pastes a GSC screenshot or link.

## Prerequisites

GSC data requires an authenticated browser session. Use a browser MCP (Playwright, Chrome DevTools, or bb-browser). Ask the user to sign in manually — never attempt to authenticate on their behalf.

## Workflow

1. **Read the report** — navigate to the "Pages" (Page indexing) report for the property. Record each reason with its page count and source (Website vs Google systems).
2. **Sample URLs per reason** — click each row and capture 5-10 example URLs. Patterns in URLs (locale prefixes, query strings, pagination, trailing slashes) reveal root causes that raw counts don't.
3. **Map reasons to causes** — use the table below. A single codebase bug usually explains thousands of URLs.
4. **Fix in code** — edit canonical tags, hreflang, sitemap, middleware, noindex rules, or error-status handlers. Prefer one surgical fix over many.
5. **Validate locally** — run the dev server, curl the URLs, confirm the headers/HTML output match expectations.
6. **Deploy** — push to production.
7. **Request re-validation in GSC** — click "Validate Fix" on each affected reason. Google re-crawls a sample, then the rest over days/weeks. See [Post-deploy GSC actions](#post-deploy-gsc-actions) below.

## Reason → Likely cause → Fix

| GSC reason | Common root cause | Fix |
|---|---|---|
| Duplicate without user-selected canonical | Same content at multiple URLs (locales, query strings, trailing slashes, www/non-www) and no `<link rel="canonical">` | Emit canonical on every page pointing to the preferred URL. For i18n, pair with `hreflang` tags per locale. |
| Duplicate, Google chose different canonical than user | Your canonical points somewhere Google disagrees with (e.g., a redirect, a 404, or a page with less content) | Make canonicals point to the same self-URL that is actually the best version; ensure it returns 200 with full content. |
| Soft 404 | Page returns HTTP 200 but content is empty, "not found", or near-empty | Return real HTTP 404/410 for missing resources. In Next.js App Router, call `notFound()` from the page/layout. |
| Not found (404) | Real 404s from stale links | Either restore the page or accept the 404 and remove from sitemap. Don't 301 unrelated 404s to homepage — that creates soft 404s. |
| Server error (5xx) | Runtime error on specific routes | Inspect server logs for those URLs. Common culprits: missing env vars, DB query failures, unhandled exceptions in SSR/edge functions. |
| Page with redirect | URL redirects; Google prefers to index the target | Remove the source URL from sitemap and internal links. The redirect itself is fine. |
| Excluded by 'noindex' tag | Intentional or accidental noindex | If intentional, ignore. If accidental, remove the meta tag or `X-Robots-Tag` header. |
| Alternate page with proper canonical tag | Expected for locale/AMP alternates | Usually fine — no action needed. |
| Crawled - currently not indexed | Google crawled but judged content too thin, duplicate, or low-value | Improve content uniqueness/depth; consolidate thin pages; strengthen internal linking. |
| Discovered - currently not indexed | Google knows the URL but hasn't crawled (often crawl-budget issues on large sites) | Reduce URL bloat (kill duplicates, pagination noise, faceted URLs), improve site speed, add internal links to priority pages. |
| Blocked by robots.txt | robots.txt disallows the URL | If unintended, update robots.txt. |

## i18n canonical pattern (common root cause of huge duplicate counts)

Next.js sites with locale prefixes (e.g., `/en/foo`, `/zh/foo`) often emit the same content under multiple paths and the root path too. Fix:

- Each localized page self-canonicalizes to its own locale URL.
- Emit `<link rel="alternate" hreflang="{locale}" href="...">` for every locale + `hreflang="x-default"`.
- Sitemap lists each locale URL separately with its `xhtml:link` alternates.
- Root domain (no locale) either redirects (301) to the default locale or is the `x-default` and matches content exactly.

## Soft 404 in Next.js App Router

```ts
// app/[locale]/skills/[id]/page.tsx
import { notFound } from "next/navigation";

export default async function Page({ params }) {
  const skill = await getSkill(params.id);
  if (!skill) notFound(); // returns real 404
  return <SkillView skill={skill} />;
}
```

## Post-deploy GSC actions

After deploying fixes, trigger GSC to re-check each affected reason. Each reason is drilled into separately; each has its own "Validate Fix" button.

### Trigger "Validate Fix" per reason (browser-automatable)

For each reason in `Pages → Why pages aren't indexed` that the fix addresses:

1. Navigate to `https://search.google.com/search-console/index?resource_id=sc-domain:<DOMAIN>`
2. Click the reason row (e.g., "Duplicate without user-selected canonical"). URL becomes `.../drilldown?...&item_key=<opaque>`.
3. At the top of the drilldown, find the **"VALIDATE FIX"** button next to "Done fixing?". It's only shown for reasons Google thinks you can act on.
4. Click it. Page updates to "Validation started — Started: {date}" with a SEE DETAILS button.
5. Go back and repeat for each actionable reason.

**Which reasons support Validate Fix:** Website-sourced errors that Google treats as your fault — `Duplicate without user-selected canonical`, `Soft 404`, `Not found (404)`, `Server error (5xx)`, `Page with redirect`, `Excluded by 'noindex' tag`, `Blocked by robots.txt`.

**Which reasons do NOT:** Google-systems signals like `Crawled - currently not indexed`, `Discovered - currently not indexed`, `Alternate page with proper canonical tag`, `Duplicate, Google chose different canonical than user`. These resolve automatically as Google re-crawls — no button to click.

Validation takes days (sample re-crawl) to weeks (full set). Track progress in the SEE DETAILS view per reason.

### Resubmitting the sitemap

For **domain properties** (`sc-domain:*`), the sitemap URL must be a full URL starting with `https://` — GSC rejects bare paths like `sitemap.xml` with "Invalid sitemap address." If the sitemap is already listed with `Success` status and a `Last read` within the past ~2 weeks, **don't bother resubmitting** — GSC re-crawls on its own schedule and re-submission doesn't speed it up. Only resubmit when:
- The sitemap URL itself changed (new index file, split by page count)
- The entry shows `Couldn't fetch` or an error status
- Last read is >30 days old and you want to nudge it

Playwright snippet for the Validate Fix loop:

```js
const reasons = ['Duplicate without', 'Soft 404', 'Server error', 'Page with redirect', 'Not found (404)'];
for (const label of reasons) {
  await page.goto('https://search.google.com/search-console/index?resource_id=sc-domain:' + domain);
  await page.evaluate((l) => {
    const row = [...document.querySelectorAll('tr')].find(r => r.innerText.includes(l));
    if (row) row.click();
  }, label);
  await page.waitForTimeout(1500);
  await page.evaluate(async () => {
    for (let i = 0; i < 20; i++) {
      const btn = [...document.querySelectorAll('button, [role="button"]')].find(b => (b.textContent||'').toUpperCase().includes('VALIDATE'));
      if (btn) { btn.click(); return; }
      await new Promise(r => setTimeout(r, 500));
    }
  });
  await page.waitForTimeout(2000);
}
```

### Interpreting validation results

- **Validation started** → Google is actively re-crawling a sample. Check back in 1-3 days.
- **Validation passed** → Fixes confirmed on the sample. The full set will be re-indexed over 1-4 weeks.
- **Validation failed** → Google re-crawled and the issue still exists on the sampled URLs. Re-inspect with URL Inspection, fix the specific case, then re-trigger.
- **Validation not started after clicking** → Rare; the button silently no-ops if Google can't schedule a crawl. Retry in a few hours.

## Verification

- `curl -I https://site.com/known-missing-id` → must be `HTTP/1.1 404`.
- `curl -s https://site.com/en/page | grep -i canonical` → one canonical, pointing to itself or the preferred variant.
- `curl -s https://site.com/en/page | grep -i hreflang` → one entry per locale + `x-default`.
- Sitemap: fetch `/sitemap.xml`, confirm no redirected or 404 URLs listed.
- GSC URL Inspection tool on a sample URL per reason — confirms Google's current view.

## Output format

When reporting GSC status to the user:

```markdown
## GSC triage — {domain}

**Indexed:** X | **Not indexed:** Y ({N} reasons)

| Reason | Count | Root cause | Fix status |
|---|---|---|---|
| ... | ... | ... | pending / fixed / N/A |

Next: {specific next action}
```

## Commit the fix

After validation is triggered and production is verified, commit the code changes. Group the SEO fixes into one commit with a descriptive message that references the GSC reasons addressed — future you (or a teammate debugging an indexing regression) needs to trace the intent from `git log` alone.

```bash
git add <changed-files>
git commit -m "$(cat <<'EOF'
fix(seo): resolve GSC indexing issues

- Drop false hreflang on locale variants; emit noindex on non-en
  skill/docs/categories pages until real translations exist.
  Addresses "Duplicate without user-selected canonical" (66K).
- Add skill-specific not-found.tsx + noindex meta for missing skills.
  Reduces "Soft 404" signal (status still 200 under OpenNext).
- Switch feed.xml to /en/skills/<id> canonical URLs.
  Addresses "Page with redirect".
EOF
)"
```

Keep the commit scope tight — don't mix SEO fixes with unrelated refactors. When the GSC dashboard shows the count dropping weeks later, `git log --grep=GSC` should surface exactly the commit that caused it.

## Notes

- GSC data lags 1-3 days. Don't expect immediate changes after a fix.
- "Validate Fix" re-checks a small sample first. Full revalidation takes 1-4 weeks.
- Reducing the not-indexed count to zero isn't the goal — some reasons (alternate pages, intentional noindex, legitimate redirects) are fine to leave.
- On large sites, crawl budget matters: fixing duplicates often boosts indexing of *other* pages because Googlebot spends less time on noise.
