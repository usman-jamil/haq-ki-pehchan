"""Build a reader's PDF of the English draft, for review.

Run: python3 tools/build_en_pdf.py
Writes build/en/book.html and build/haq-ki-pehchan-en-draft.pdf (build/ is
ignored by git).

What the reader sees, and nothing else:
- the title page, then the dedication and the note on how the booklet
  was written (en/front-matter.md), each on its own page;
- the preface, the introduction and chapters 1 to 7, each starting on a
  new page;
- each illustration brief replaced by the accepted picture from
  en/illustrations/chN/, with its ID in small type for reviewers;
- the "Answers" sections gathered into an answers page at the back, then
  the further reading.
Left out: the Status line, HTML comments (notes for writers), and the
"Claims to verify" sections.

The converter handles only the Markdown the chapters use: headings,
paragraphs, bold, italic, code, "- " lists, "|" tables, ">" quotes and
">" briefs. A brief that names a diagram in `en/figures/` (the
introduction's figures I.1 to I.7) shows that diagram.
Without Google Chrome at the path below, only the HTML is written.
"""
import glob
import html
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "build")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

WIDTHS = {"full width": "100%", "half page": "82%", "half width": "58%", "small": "45%"}


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", s)
    return s


def picture(brief):
    m = re.match(r"\*\*(?:Illustration|Figure) ([0-9A-Z]+)\.(\d+) \(([^)]*)\)",
                 brief)
    if not m:
        sys.exit("cannot read brief: " + brief[:60])
    ch, n, size = m.groups()
    width = "60%"
    for key in ("full width", "half page", "half width", "small"):
        if key in size:
            width = WIDTHS[key]
            break
    # A brief that names a diagram in en/figures/ shows that file (the
    # introduction's summary diagrams).
    svg = re.search(r"`(en/figures/[^`]+\.svg)`", brief)
    if svg:
        files = [os.path.join(ROOT, svg.group(1))]
        if not os.path.exists(files[0]):
            sys.exit(f"missing diagram for {ch}.{n}: {svg.group(1)}")
    else:
        files = glob.glob(os.path.join(ROOT, "en", "illustrations",
                                       f"ch{ch}", f"{ch}.{n}-*.png"))
    if not files:
        # Not drawn yet: a placeholder keeps the page count honest.
        return (f'<figure><div class="todo">{ch}.{n}: to be drawn</div>'
                f'<figcaption>{ch}.{n}</figcaption></figure>')
    if len(files) != 1:
        sys.exit(f"no single picture for {ch}.{n}: {files}")
    rel = os.path.relpath(files[0], os.path.join(OUT, "en"))
    return (f'<figure><img src="{rel}" style="width:{width}">'
            f'<figcaption>{ch}.{n}</figcaption></figure>')


def table(b):
    """A Markdown table: header row, divider row, body rows."""
    rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in b]
    head, body = rows[0], [r for r in rows[2:]]
    out = ["<table><thead><tr>"]
    out += [f"<th>{inline(c)}</th>" for c in head]
    out.append("</tr></thead><tbody>")
    for r in body:
        out.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r)
                   + "</tr>")
    out.append("</tbody></table>")
    return "".join(out)


def blocks(lines):
    """Group lines into blocks separated by blank lines."""
    block = []
    for line in lines:
        if line.strip():
            block.append(line)
        elif block:
            yield block
            block = []
    if block:
        yield block


def convert(lines):
    out = []
    for b in blocks(lines):
        first = b[0]
        if re.match(r"> \*\*(Illustration|Figure) [0-9A-Z]", first):
            out.append(picture(" ".join(l[2:] for l in b)))
        elif first.startswith("|") and len(b) > 1 and set(
                b[1].replace("|", "").strip()) <= set("-: "):
            out.append(table(b))
        elif first.startswith(">"):
            quote = " ".join(l[1:].strip() for l in b)
            out.append(f"<blockquote>{inline(quote)}</blockquote>")
        elif first.startswith("#"):
            level = len(first) - len(first.lstrip("#"))
            out.append(f"<h{level}>{inline(first[level:].strip())}"
                       f"</h{level}>")
            if len(b) > 1:
                out.append(f"<p>{inline(' '.join(b[1:]))}</p>")
        elif first.startswith("- "):
            items, cur = [], []
            for l in b:
                if l.startswith("- "):
                    if cur:
                        items.append(" ".join(cur))
                    cur = [l[2:]]
                else:
                    cur.append(l.strip())
            items.append(" ".join(cur))
            out.append("<ul>" + "".join(f"<li>{inline(i)}</li>"
                                        for i in items) + "</ul>")
        else:
            out.append(f"<p>{inline(' '.join(l.strip() for l in b))}</p>")
    return "\n".join(out)


def split(path):
    """Return (body lines, answers lines, reading lines, back lines)."""
    text = open(path, encoding="utf-8").read()
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    text = re.sub(r"^Status:.*$", "", text, flags=re.M)
    parts = re.split(r"^(## .*)$", text, flags=re.M)
    body, answers, reading, back = [parts[0]], [], [], []
    for head, content in zip(parts[1::2], parts[2::2]):
        if head.startswith("## Claims to verify"):
            continue
        if head.startswith("## Answers"):
            answers.append(content)
        elif head.startswith("## Further reading"):
            reading.append(content)
        elif head.startswith("## Inside back cover"):
            back.append(content)
        else:
            body.append(head + content)
    lines = "".join(body).split("\n")
    return (lines, "".join(answers).split("\n"),
            "".join(reading).split("\n"), "".join(back).split("\n"))


CSS = """
@page { size: A5; margin: 16mm 15mm 18mm 15mm; }
@page front { margin: 0; }
.frontcover { page: front; width: 150mm; height: 210mm; margin: 0 -1mm; overflow: hidden; }
.frontcover img { width: 100%; height: 100%; object-fit: cover; display: block; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { font-family: Georgia, 'Times New Roman', serif; font-size: 10.5pt;
       line-height: 1.5; color: #1E2A44; background: #fff; }
h1 { font-size: 20pt; margin: 0 0 10pt; break-before: page; }
h2 { font-size: 13pt; margin: 16pt 0 4pt; break-after: avoid; }
p { margin: 0 0 7pt; text-align: left; }
ul { margin: 0 0 8pt; padding-left: 16pt; }
li { margin-bottom: 4pt; }
code { font-size: 9pt; }
blockquote { margin: 8pt 18pt; font-style: italic; }
figure { margin: 10pt 0; text-align: center; break-inside: avoid; }
table { border-collapse: collapse; margin: 8pt auto; break-inside: avoid; }
th, td { border-bottom: 0.5pt solid #999; padding: 2pt 10pt; text-align: left; }
figure img { max-width: 100%; }
figcaption { font: 7pt Helvetica, Arial, sans-serif; color: #8a8f9c;
             margin-top: 2pt; }
.cover { height: 170mm; display: flex; flex-direction: column;
         justify-content: center; text-align: center; }
.cover h1 { break-before: auto; font-size: 24pt; }
.cover .sub { font-size: 12pt; font-style: italic; margin: 8pt 0 24pt; }
.dedication { height: 150mm; display: flex; align-items: center;
              justify-content: center; text-align: center; font-style: italic;
              font-size: 12pt; break-before: page; padding: 0 12mm; }
.about { break-before: page; }
.back { break-before: page; }
.todo { height: 45mm; border: 1px dashed #1E2A44; display: flex;
        align-items: center; justify-content: center; font-style: italic; }
.about h2 { margin-top: 0; }
.cover .note { font: 8pt Helvetica, Arial, sans-serif; color: #8a8f9c;
               margin-top: 30pt; }
"""

COVER = """<div class="cover">
<h1>Does the recognition of truth depend on proof?</h1>
<div class="sub">In the light of mathematics and modern research</div>
<div>From the thinking of Muhammad Usman Jamil Bhatti</div>
<div>Written by Claude</div>
<div class="note">English reading copy. The booklet is printed in Urdu;
English titles are working translations. Picture IDs in small grey type
are for reviewers and will not be printed.</div>
</div>"""


def front_matter():
    """The dedication page, then the note on how the booklet was written."""
    lines = split(os.path.join(ROOT, "en", "front-matter.md"))[0]
    text = "\n".join(lines)
    out = []
    for section in re.split(r"^## ", text, flags=re.M)[1:]:
        head, _, body = section.partition("\n")
        if head.strip() == "Dedication":
            out.append(f'<div class="dedication"><p>'
                       f'{inline(" ".join(body.split()))}</p></div>')
        else:
            out.append(f'<div class="about"><h2>{inline(head.strip())}</h2>'
                       f'{convert(body.split(chr(10)))}</div>')
    return "\n".join(out)


def main():
    os.makedirs(os.path.join(OUT, "en"), exist_ok=True)
    cover = os.path.relpath(os.path.join(ROOT, "en", "figures", "cover.png"),
                            os.path.join(OUT, "en"))
    front = f'<div class="frontcover"><img src="{cover}"></div>'
    parts, answers, reading, back = [front, COVER, front_matter()], [], [], []
    for path in sorted(glob.glob(os.path.join(ROOT, "en", "0*.md"))):
        lines, ans, rd, bk = split(path)
        if any(l.strip() for l in bk):
            back.append(convert(bk))
        parts.append(convert(lines))
        if any(l.strip() for l in ans):
            title = next(l for l in lines if l.startswith("# "))[2:]
            answers.append(f"<h2>{inline(title)}</h2>" + convert(ans))
        if any(l.strip() for l in rd):
            # Keep the list only; the note above it is for the writers.
            reading.append(convert([l for l in rd if l.startswith(("- ", "  "))
                                    or not l.strip()]))
    parts.append("<h1>Answers</h1>" + "\n".join(answers))
    parts.append("<h1>Further reading</h1>" + "\n".join(reading))
    # Inside back cover: the bookmark, on a page of its own.
    parts.extend(f'<section class="back">{b}</section>' for b in back)
    doc = (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">'
           f'<title>Haq ki Pehchan: English draft</title>'
           f'<style>{CSS}</style></head><body>{"".join(parts)}'
           f'</body></html>')
    page = os.path.join(OUT, "en", "book.html")
    with open(page, "w", encoding="utf-8") as f:
        f.write(doc)
    print("wrote", os.path.relpath(page, ROOT))
    if not os.path.exists(CHROME):
        print("Google Chrome not found; PDF not written")
        return
    pdf = os.path.join(OUT, "haq-ki-pehchan-en-draft.pdf")
    subprocess.run([CHROME, "--headless", "--disable-gpu",
                    "--no-pdf-header-footer", f"--print-to-pdf={pdf}",
                    "file://" + page], check=True,
                   stderr=subprocess.DEVNULL)
    print("wrote", os.path.relpath(pdf, ROOT))


if __name__ == "__main__":
    main()
