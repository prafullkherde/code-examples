"""Utility to extract a domain from a URL.

The function returns a small, structured dictionary that mirrors the
behaviour of the original Firecrawl example (returning a JSON‑like
object), but it works entirely offline and uses only the standard
library.
"""

from urllib.parse import urlparse
from typing import Dict


def extract_domain(url: str) -> Dict[str, str]:
    """Return a dictionary containing the original URL and its domain.

    Parameters
    ----------
    url: str
        The URL to process.

    Returns
    -------
    dict
        ``{"original": <input>, "domain": <lower‑cased netloc>}``

    Raises
    ------
    ValueError
        If the URL does not contain a network location component.
    """
    if not isinstance(url, str):
        raise TypeError("url must be a string")

    parsed = urlparse(url.strip())
    domain = parsed.netloc.lower()
    if not domain:
        # When the scheme is missing, urlparse puts the whole string
        # into ``path`` – treat that as an invalid URL for this simple
        # implementation.
        raise ValueError(f"Unable to extract domain from '{url}'")

    return {"original": url, "domain": domain}
