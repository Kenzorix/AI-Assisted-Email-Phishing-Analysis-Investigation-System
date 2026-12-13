# ingest_eml.py
import sys, json, hashlib, re
from email import policy
from email.parser import BytesParser
from email.utils import getaddresses
from html.parser import HTMLParser
from pathlib import Path

URL_RE = re.compile(r'https?://[^\s<>"\')\]]+', re.IGNORECASE)

class LinkExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []   # (href, visible_text)
        self._href = None
        self._text = []
    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self._href = dict(attrs).get("href")
            self._text = []
    def handle_data(self, data):
        if self._href is not None:
            self._text.append(data)
    def handle_endtag(self, tag):
        if tag == "a" and self._href:
            self.links.append((self._href, "".join(self._text).strip()))
            self._href = None

def ingest(path):
    raw = Path(path).read_bytes()
    msg = BytesParser(policy=policy.default).parsebytes(raw)

    # Bodies
    plain = msg.get_body(preferencelist=("plain",))
    html = msg.get_body(preferencelist=("html",))
    plain_text = plain.get_content() if plain else ""
    html_text = html.get_content() if html else ""

    # URLs (plain text, raw HTML, and anchor href vs. visible text)
    parser = LinkExtractor()
    parser.feed(html_text)
    urls = set(URL_RE.findall(plain_text)) | set(URL_RE.findall(html_text))
    urls |= {h for h, _ in parser.links if h}

    # Attachments (metadata + hashes only; nothing is opened or executed)
    attachments = []
    for part in msg.iter_attachments():
        data = part.get_payload(decode=True) or b""
        attachments.append({
            "filename": part.get_filename(),
            "content_type": part.get_content_type(),
            "size": len(data),
            "sha256": hashlib.sha256(data).hexdigest(),
        })

    return {
        "source_file": str(path),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "headers": {
            "from": str(msg["From"]), "to": str(msg["To"]),
            "reply_to": str(msg["Reply-To"]), "return_path": str(msg["Return-Path"]),
            "subject": str(msg["Subject"]), "date": str(msg["Date"]),
            "message_id": str(msg["Message-ID"]),
            "received": [str(r) for r in msg.get_all("Received", [])],
            "authentication_results": [str(a) for a in msg.get_all("Authentication-Results", [])],
            "received_spf": str(msg["Received-SPF"]),
        },
        "sender_addresses": [a for _, a in getaddresses(msg.get_all("From", []))],
        "recipient_addresses": [a for _, a in getaddresses(msg.get_all("To", []))],
        "body_plain": plain_text,
        "body_html": html_text,
        "links": [{"href": h, "text": t} for h, t in parser.links],
        "urls": sorted(urls),
        "attachments": attachments,
    }

if __name__ == "__main__":
    src = Path(sys.argv[1])
    out = Path(sys.argv[2] if len(sys.argv) > 2 else src.with_suffix(".evidence.json"))
    out.write_text(json.dumps(ingest(src), indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Evidence written to {out}")