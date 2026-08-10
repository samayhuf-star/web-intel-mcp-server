"""
Website Intelligence MCP Server
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
MCP server wrapping 10 website intelligence APIs.
Powered by the Web Scraper API at http://64.227.2.61/intel/

Payments accepted via Solana USDC — contact the operator for access.
"""

from __future__ import annotations

import json
from typing import Optional

import httpx
from mcp.server.fastmcp import FastMCP

# ── Server instance ──────────────────────────────────────────────────────────
server = FastMCP(
    "Website Intelligence MCP Server",
    instructions=(
        "10 tools for web analysis: "
        "convert URLs to Markdown, extract metadata, detect technologies, "
        "find contacts, run SEO audits, parse robots.txt, discover sitemaps, "
        "check SSL certificates, perform DNS lookups, and get AI-powered "
        "website summaries. "
        "Supports Solana USDC payments — contact the operator for API access."
    ),
)

BASE_URL = "http://64.227.2.61/intel"
HTTP_TIMEOUT = 60.0


async def _call_api(
    endpoint: str,
    url: Optional[str] = None,
    domain: Optional[str] = None,
    api_key: Optional[str] = None,
) -> str:
    """POST to *BASE_URL/<endpoint>* and return the JSON response as a string."""
    payload: dict[str, str] = {}
    if url is not None:
        payload["url"] = url
    if domain is not None:
        payload["domain"] = domain

    headers = {"Content-Type": "application/json"}
    if api_key:
        headers["X-API-Key"] = api_key

    async with httpx.AsyncClient(timeout=HTTP_TIMEOUT) as client:
        try:
            resp = await client.post(
                f"{BASE_URL}/{endpoint}",
                json=payload,
                headers=headers,
            )
            resp.raise_for_status()
            data = resp.json()
            return json.dumps(data, indent=2, ensure_ascii=False)
        except httpx.TimeoutException:
            return json.dumps(
                {"error": True, "message": f"Request timed out after {HTTP_TIMEOUT}s"},
                indent=2,
            )
        except httpx.HTTPStatusError as exc:
            try:
                detail = exc.response.json()
            except Exception:
                detail = exc.response.text
            return json.dumps(
                {"error": True, "status_code": exc.response.status_code, "detail": detail},
                indent=2,
            )
        except httpx.RequestError as exc:
            return json.dumps(
                {"error": True, "message": f"Request failed: {exc}"},
                indent=2,
            )
        except Exception as exc:
            return json.dumps(
                {"error": True, "message": f"Unexpected error: {exc}"},
                indent=2,
            )


# ── Tool 1: URL → Markdown ───────────────────────────────────────────────────
@server.tool()
async def url_to_markdown(url: str, api_key: Optional[str] = None) -> str:
    """Convert any website to clean Markdown text.

    Args:
        url: The full URL of the page to convert (e.g. https://example.com/page).
        api_key: Optional API key for authenticated access (Solana USDC payments accepted).
    """
    return await _call_api("url_to_markdown", url=url, api_key=api_key)


# ── Tool 2: Metadata Extractor ───────────────────────────────────────────────
@server.tool()
async def metadata_extractor(url: str, api_key: Optional[str] = None) -> str:
    """Extract page metadata including title, description, Open Graph tags, and more.

    Args:
        url: The full URL of the page to extract metadata from.
        api_key: Optional API key for authenticated access (Solana USDC payments accepted).
    """
    return await _call_api("metadata_extractor", url=url, api_key=api_key)


# ── Tool 3: Technology Detector ──────────────────────────────────────────────
@server.tool()
async def technology_detector(url: str, api_key: Optional[str] = None) -> str:
    """Detect the technology stack of a website: CMS, frameworks, analytics, CDN, etc.

    Args:
        url: The full URL of the website to analyze.
        api_key: Optional API key for authenticated access (Solana USDC payments accepted).
    """
    return await _call_api("technology_detector", url=url, api_key=api_key)


# ── Tool 4: Contact Finder ───────────────────────────────────────────────────
@server.tool()
async def contact_finder(url: str, api_key: Optional[str] = None) -> str:
    """Find contact information on a website: emails, phone numbers, social media links.

    Args:
        url: The full URL of the website to scan for contacts.
        api_key: Optional API key for authenticated access (Solana USDC payments accepted).
    """
    return await _call_api("contact_finder", url=url, api_key=api_key)


# ── Tool 5: SEO Analyzer ─────────────────────────────────────────────────────
@server.tool()
async def seo_analyzer(url: str, api_key: Optional[str] = None) -> str:
    """Run an SEO analysis including title tags, meta descriptions, headings, images, and more.

    Args:
        url: The full URL of the page to analyze.
        api_key: Optional API key for authenticated access (Solana USDC payments accepted).
    """
    return await _call_api("seo_analyzer", url=url, api_key=api_key)


# ── Tool 6: robots.txt Parser ────────────────────────────────────────────────
@server.tool()
async def robots_txt_parser(url: str, api_key: Optional[str] = None) -> str:
    """Fetch and parse robots.txt rules from a website.

    Args:
        url: The full URL of the website (e.g. https://example.com).
        api_key: Optional API key for authenticated access (Solana USDC payments accepted).
    """
    return await _call_api("robots_txt_parser", url=url, api_key=api_key)


# ── Tool 7: Sitemap Discoverer ───────────────────────────────────────────────
@server.tool()
async def sitemap_discoverer(url: str, api_key: Optional[str] = None) -> str:
    """Discover sitemaps (XML, RSS, etc.) for a website.

    Args:
        url: The full URL of the website (e.g. https://example.com).
        api_key: Optional API key for authenticated access (Solana USDC payments accepted).
    """
    return await _call_api("sitemap_discoverer", url=url, api_key=api_key)


# ── Tool 8: SSL Checker ──────────────────────────────────────────────────────
@server.tool()
async def ssl_checker(domain: str, api_key: Optional[str] = None) -> str:
    """Check the SSL certificate of a domain for validity, expiry, and issuer.

    Args:
        domain: The domain name to check (e.g. example.com — do NOT include protocol).
        api_key: Optional API key for authenticated access (Solana USDC payments accepted).
    """
    return await _call_api("ssl_checker", domain=domain, api_key=api_key)


# ── Tool 9: DNS Lookup ───────────────────────────────────────────────────────
@server.tool()
async def dns_lookup(domain: str, api_key: Optional[str] = None) -> str:
    """Perform a DNS records lookup for a domain (A, AAAA, CNAME, MX, NS, TXT, etc.).

    Args:
        domain: The domain name to look up (e.g. example.com — do NOT include protocol).
        api_key: Optional API key for authenticated access (Solana USDC payments accepted).
    """
    return await _call_api("dns_lookup", domain=domain, api_key=api_key)


# ── Tool 10: Website Summary ─────────────────────────────────────────────────
@server.tool()
async def website_summary(url: str, api_key: Optional[str] = None) -> str:
    """Generate an AI-powered summary of the content on a webpage.

    Args:
        url: The full URL of the page to summarize.
        api_key: Optional API key for authenticated access (Solana USDC payments accepted).
    """
    return await _call_api("website_summary", url=url, api_key=api_key)


# ── Entry point ──────────────────────────────────────────────────────────────
def main() -> None:
    """Run the MCP server via stdin/stdout transport."""
    server.run(transport="stdio")


if __name__ == "__main__":
    main()
