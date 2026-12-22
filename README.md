# SiteAuditor

A lightweight website health checker that audits SEO, performance, and broken links — right from your terminal.

![Python](https://img.shields.io/badge/python-3.10+-blue)
![License](https://img.shields.io/badge/license-MIT-green)

## Why SiteAuditor?

Most audit tools are slow web apps behind registration walls. SiteAuditor is a single command that gives you a complete audit report in seconds, no account required.

## Features

- **SEO Audit** — title, meta description, H1, Open Graph, viewport, canonical, alt text
- **Performance Check** — response time, page size, gzip, caching headers, HSTS, CSP
- **Broken Link Detection** — crawl internal links and flag 404s and failures
- **Exit Code Scoring** — `0` if score >= 70, `1` if the site needs work (perfect for CI)
- **CSV & JSON Export** — feed results to your own tooling

## Interpreting a report

SiteAuditor scores an HTTP error page as zero and stops there. A successful response receives a heuristic score. Decorative images with an explicit empty alt attribute are excluded from the count of images lacking the attribute. The tool does not certify performance, security or accessibility. Run only on sites you are authorized to audit.

## Install and run

[Download the Windows x64 executable](https://github.com/danyblitz-bit/site-auditor/releases/latest/download/site-auditor.exe) or use [Scoop](https://github.com/danyblitz-bit/scoop-bucket). The portable file runs directly as `site-auditor.exe`. Package managers provide the shorter `siteauditor` command.

On macOS or Linux with [Homebrew](https://github.com/danyblitz-bit/homebrew-tap), run `brew install danyblitz-bit/tap/site-auditor`.

To install the Python package from [this release](https://github.com/danyblitz-bit/site-auditor/releases/tag/v1.0.1), run the following command in a virtual environment.

```sh
python -m pip install https://github.com/danyblitz-bit/site-auditor/releases/download/v1.0.1/danyblitz_site_auditor-1.0.1-py3-none-any.whl
```

### Examples

```sh
siteauditor --version

siteauditor https://example.com --json report.json --csv report.csv
```

Run the audit only on sites you have permission to test.

## Options

| Flag | Description | Default |
|------|-------------|---------|
| `--timeout` | Request timeout in seconds | `15` |
| `--max-links` | Max internal links to check | `50` |
| `--csv FILE` | Export results to CSV | - |
| `--json FILE` | Export results to JSON | - |
| `--user-agent` | Custom User-Agent | `SiteAuditor/1.0.1` |

## Example Output

```
  SiteAudit Report
  https://example.com
  Score: 75/100 (Grade C)
```

## Report a bug

[Open an issue](https://github.com/danyblitz-bit/site-auditor/issues/new/choose) with your version, operating system, reproduction steps and the expected and actual results. Use a synthetic example. Keep personal files, configurations, tokens and sensitive logs out of public reports.

## License

MIT
