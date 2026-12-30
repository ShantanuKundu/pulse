import json
from pathlib import Path
from bs4 import BeautifulSoup


def extract_notices(html: str, source_name: str) -> list[dict]:
    """Extract recruitment notices from HTML into Pulse's standard format."""
    soup = BeautifulSoup(html, "html.parser")
    notices = []

    for card in soup.select("article.notice-card"):
        link_tag = card.select_one("a.notice-link")
        published_tag = card.select_one("p.published-date")
        deadline_tag = card.select_one("p.deadline")

        title = link_tag.get_text(strip=True) if link_tag else None
        source_url = link_tag.get("href") if link_tag else None
        published_date = published_tag.get_text(strip=True) if published_tag else None
        deadline = deadline_tag.get_text(strip=True) if deadline_tag else None

        notices.append(
            {
                "source": source_name,
                "title": title,
                "category": "government_job",
                "published_date": published_date,
                "deadline": deadline,
                "source_url": source_url,
                "extraction_status": "success" if title and source_url else "partial",
            }
        )

    return notices


if __name__ == "__main__":
    fixture_path = Path("tests/fixtures/sample_notices.html")
    raw_html = fixture_path.read_text(encoding="utf-8")

    results = extract_notices(raw_html, source_name="Example Recruitment Organisation")
    print(f"Extracted {len(results)} notice(s):")
    print(json.dumps(results, indent=2))