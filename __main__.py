"""SiteAuditor — analyze a website's health: SEO, performance, broken links."""
import sys
import argparse

if __package__:
    from ._version import __version__
else:
    from _version import __version__

try:
    from .checker import audit_site
    from .report import print_report, export_csv, export_json
except ImportError:
    # PyInstaller one-file runs this script without a package context.
    from checker import audit_site
    from report import print_report, export_csv, export_json


def report_to_email(result):
    import webbrowser
    from urllib.parse import quote

    body = f"SiteAuditor score {result['score']}. Describe the issue without confidential URLs or data."
    subject = "[TOOL-REPORT] site-auditor"
    webbrowser.open(f"mailto:8odd.studios8@gmail.com?subject={quote(subject)}&body={quote(body)}")


def main():
    parser = argparse.ArgumentParser(
        prog="site-auditor",
        description="Audit a website for SEO, performance, and broken links.",
    )
    parser.add_argument("url", help="Target URL to audit")
    parser.add_argument("--timeout", type=int, default=15, help="Request timeout in seconds (default: 15)")
    parser.add_argument("--max-links", type=int, default=50, help="Max internal links to check (default: 50)")
    parser.add_argument("--csv", metavar="FILE", help="Export results to CSV")
    parser.add_argument("--json", metavar="FILE", help="Export results to JSON")
    parser.add_argument("--user-agent", default=f"SiteAuditor/{__version__}", help="Custom User-Agent string")
    parser.add_argument("--report", action="store_true", help="Open a pre-filled email to report an issue")
    parser.add_argument("--version", action="version", version=f"SiteAuditor {__version__}")
    args = parser.parse_args()
    if args.timeout <= 0 or args.max_links < 0:
        parser.error("--timeout must be positive and --max-links must be non-negative")

    url = args.url
    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    result = audit_site(url, timeout=args.timeout, max_links=args.max_links, user_agent=args.user_agent)
    print_report(result)

    if args.csv:
        export_csv(result, args.csv)
        print(f"\n  CSV exported to {args.csv}")
    if args.json:
        export_json(result, args.json)
        print(f"\n  JSON exported to {args.json}")
    if args.report:
        report_to_email(result)
        print("\n  Requested an email draft. Review it before sending.")

    sys.exit(0 if result["score"] >= 70 else 1)


if __name__ == "__main__":
    main()
