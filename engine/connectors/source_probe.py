import httpx
from bs4 import BeautifulSoup

CANDIDATE_SOURCES = [
    ("IBPS Official", "https://www.ibps.in/"),
    ("SBI Careers", "https://sbi.bank.in/web/careers/current-openings"),
]

BLOCK_MARKERS = (
    "access denied",
    "verify you are human",
    "just a moment",
    "captcha",
    "request blocked",
)


def classify_response(status_code: int, html: str) -> str:
    """Classify the HTTP response using Pulse's accessibility categories."""
    if status_code == 403:
        return "INACCESSIBLE (HTTP 403)"
    if status_code != 200:
        return f"UNEXPECTED_STATUS (HTTP {status_code})"

    cleaned = html.strip()
    if len(cleaned) < 200:
        return "EMPTY_OR_TINY_RESPONSE"

    lowered = cleaned.lower()
    if any(marker in lowered for marker in BLOCK_MARKERS):
        return "BLOCKED (Verification / WAF page)"

    return "ACCESSIBLE (Valid HTML)"


def probe_source(name: str, url: str) -> None:
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) PulseFeasibilityCheck/0.1"
    }
    print(f"\n--- Probing: {name} ---")
    print(f"Requested URL : {url}")

    try:
        with httpx.Client(timeout=20.0, follow_redirects=True, headers=headers) as client:
            response = client.get(url)

        soup = BeautifulSoup(response.text, "html.parser")
        page_title = soup.title.get_text(strip=True) if soup.title else "(no title tag)"
        verdict = classify_response(response.status_code, response.text)

        print(f"Final URL     : {response.url}")
        print(f"HTTP Status   : {response.status_code}")
        print(f"HTML Length   : {len(response.text)} chars")
        print(f"Page Title    : {page_title}")
        print(f"Verdict       : {verdict}")
    except httpx.HTTPError as exc:
        print(f"Network Error : {type(exc).__name__}: {exc}")


if __name__ == "__main__":
    for source_name, source_url in CANDIDATE_SOURCES:
        probe_source(source_name, source_url)