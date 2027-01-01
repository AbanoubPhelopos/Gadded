"""Convert the already-rendered HTML report to PDF."""
from __future__ import annotations

from weasyprint import CSS, HTML

_PRINT = CSS(string="""
@page { size: A4; margin: 14mm }
body { margin: 0 !important; padding: 0 !important; max-width: none !important; background: #fff !important; font-size: 10pt }
th, td { padding: 1.2mm !important; font-size: 7.5pt !important; overflow-wrap: break-word }
h2, h3 { break-after: avoid }
tr { break-inside: avoid }
""")


def _no_external_resources(url: str, *_args, **_kwargs):
    """The report is self-contained; never fetch anything a user could have injected."""
    raise ValueError("external resources are not allowed in reports")


def render_pdf(html: str) -> bytes:
    return HTML(string=html, url_fetcher=_no_external_resources).write_pdf(stylesheets=[_PRINT])
