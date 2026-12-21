# SiteAuditor

A lightweight website health checker that audits SEO, performance, and broken links — right from your terminal.

![Python](https://img.shields.io/badge/python-3.9+-blue)
![License](https://img.shields.io/badge/license-MIT-green)

## Why SiteAuditor?

Most audit tools are slow web apps behind registration walls. SiteAuditor is a single command that gives you a complete audit report in seconds, no account required.

## Features

- **SEO Audit** — title, meta description, H1, Open Graph, viewport, canonical, alt text
- **Performance Check** — response time, page size, gzip, caching headers, HSTS, CSP
- **Broken Link Detection** — crawl internal links and flag 404s and failures
- **Exit Code Scoring** — `0` if score >= 70, `1` if the site needs work (perfect for CI)
- **CSV & JSON Export** — feed results to your own tooling

## Don't want to run it yourself?

SiteAuditor is free and always will be. But the report is only half of the work —
the other half is knowing which of those findings actually costs you traffic and
what to change.

That's what I do for €49: I run the audit on your site, read the results, and send
you a PDF with the problems ranked by impact and the exact fix for each one. Report
within 24 hours. No subscription, nothing to install.

[**Get your site audited — €49**](https://danyblitz.gumroad.com/l/jsuyla)

## Interpreting a report

The current source scores an HTTP error page as zero and stops there. A successful response receives a heuristic score. Decorative images with an explicit empty alt attribute are excluded from the count of images lacking the attribute. The tool does not certify performance, security or accessibility. Run only on sites you are authorized to audit.

## Install & Run

```bash
pip install danyblitz-site-auditor

siteauditor https://your-site.com
siteauditor https://your-site.com --json report.json --csv report.csv
```

Prefer running from source? `pip install -r requirements.txt` then `python __main__.py https://your-site.com`.

Need a standalone `.exe`? Get the [releases](../../releases/latest) build.

## Options

| Flag | Description | Default |
|------|-------------|---------|
| `--timeout` | Request timeout in seconds | `15` |
| `--max-links` | Max internal links to check | `50` |
| `--csv FILE` | Export results to CSV | - |
| `--json FILE` | Export results to JSON | - |
| `--user-agent` | Custom User-Agent | `SiteAuditor/1.0` |

## Example Output

```
  SiteAudit Report
  https://example.com
  Score: 75/100 (Grade C)
```

## Support the Project

SiteAuditor is free and open source. Like it?

- [Get your site audited — €49](https://danyblitz.gumroad.com/l/jsuyla) — I run the audit and send you the fixes
- [Get your site audited — €49](https://danyblitz.gumroad.com/l/jsuyla) — I run the audit and send you the fixes
- [Buy me a coffee](https://danyblitz.gumroad.com/l/hrvpiu) — one-time support

## Report a bug

[Open an issue](https://github.com/danyblitz-bit/site-auditor/issues/new/choose) with your version, operating system, reproduction steps and the expected and actual results. Use a synthetic example. Keep personal files, configurations, tokens and sensitive logs out of public reports.

## License

MIT