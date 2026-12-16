"""Build a reading PDF of the Urdu draft, in Nastaliq.

Writes build/ur/book.html and build/haq-ki-pehchan-ur-draft.pdf (A5,
right to left, Noto Nastaliq Urdu). The order follows build_en_pdf.py:
the cover, a title page, the front matter, the preface, the
introduction and chapters 1 to 7, then the answers, further reading and
the bookmark at the back.

Left out, because they are not for print: Status lines, HTML comments,
the "Translator's notes" and "Self-check" sections, the [n] markers that
point to those notes, the English figure briefs' label tables, and the
writers' note above the reading list. A figure brief that names a
diagram in en/figures/ shows the Urdu version of it from ur/figures/.

Run: python3 tools/build_ur_pdf.py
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

WIDTHS = {"full width": "100%", "half page": "82%", "half width": "58%",
          "small": "45%"}

ANSWERS = "## جوابات"
READING = "## مزید مطالعہ"
# The inside-back-cover section; the translation has used both names.
BACK = ("## پچھلے سرورق", "## سرورقِ آخر")
DEDICATION = "انتساب"


def inline(s):
    s = re.sub(r"\s*(\[\d+\]\s*)+$", "", s)          # note markers at the end
    s = re.sub(r"\s*\[\d+\](?=[\s۔،؛:])", "", s)     # and inside a sentence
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
    for key in WIDTHS:
        if key in size:
            width = WIDTHS[key]
            break
    svg = re.search(r"`en/figures/([^`]+\.svg)`", brief)
    files = []
    if svg:
        files = [p for p in (os.path.join(ROOT, "ur", "figures", svg.group(1)),
                             os.path.join(ROOT, "en", "figures", svg.group(1)))
                 if os.path.exists(p)][:1]
    if not files:
        files = glob.glob(os.path.join(ROOT, "ur", "illustrations",
                                       f"ch{ch}", f"{ch}.{n}-*.png"))[:1]
    if not files:
        return (f'<figure><div class="todo">{ch}.{n}</div>'
                f'<figcaption>{ch}.{n}</figcaption></figure>')
    rel = os.path.relpath(files[0], os.path.join(OUT, "ur"))
    return (f'<figure><img src="{rel}" style="width:{width}">'
            f'<figcaption>{ch}.{n}</figcaption></figure>')


def table(b):
    rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in b]
    if rows[0] and rows[0][0] == "Figure":
        return ""                      # English-to-Urdu label list, not text
    out = ["<table><thead><tr>"]
    out += [f"<th>{inline(c)}</th>" for c in rows[0]]
    out.append("</tr></thead><tbody>")
    for r in rows[2:]:
        out.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r)
                   + "</tr>")
    out.append("</tbody></table>")
    return "".join(out)


def blocks(lines):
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
        elif re.fullmatch(r"\[\d+\]( \[\d+\])*", first.strip()):
            continue                   # a line holding only note markers
        elif first.strip() == "---":
            continue
        elif first.startswith(">"):
            paras = " ".join(l[1:].strip() if l[1:].strip() else "\n"
                             for l in b).split("\n")
            out.append("<blockquote>" + "".join(
                f"<p>{inline(p.strip())}</p>" for p in paras if p.strip())
                + "</blockquote>")
        elif first.startswith("#"):
            level = len(first) - len(first.lstrip("#"))
            out.append(f"<h{level}>{inline(first[level:].strip())}"
                       f"</h{level}>")
            if len(b) > 1:
                out.append(f"<p>{inline(' '.join(b[1:]))}</p>")
        elif re.match(r"(- |\d+\. )", first):
            tag = "ul" if first.startswith("- ") else "ol"
            items, cur = [], []
            for l in b:
                if re.match(r"(- |\d+\. )", l):
                    if cur:
                        items.append(" ".join(cur))
                    cur = [re.sub(r"^(- |\d+\. )", "", l)]
                else:
                    cur.append(l.strip())
            items.append(" ".join(cur))
            out.append(f"<{tag}>" + "".join(f"<li>{inline(i)}</li>"
                                             for i in items) + f"</{tag}>")
        else:
            out.append(f"<p>{inline(' '.join(l.strip() for l in b))}</p>")
    return "\n".join(out)


def split(path):
    """Return (body, answers, reading, back) as lists of lines."""
    text = open(path, encoding="utf-8").read()
    text = re.split(r"^## Translator", text, flags=re.M)[0]
    text = re.split(r"^## Self-check", text, flags=re.M)[0]
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    text = re.sub(r"^Status:.*$", "", text, flags=re.M)
    parts = re.split(r"^(## .*)$", text, flags=re.M)
    body, answers, reading, back = [parts[0]], [], [], []
    for head, content in zip(parts[1::2], parts[2::2]):
        if head.startswith(ANSWERS):
            answers.append(content)
        elif head.startswith(READING):
            reading.append(content)
        elif head.startswith(BACK):
            back.append(content)
        else:
            body.append(head + content)
    lines = lambda xs: "".join(xs).split("\n")
    return lines(body), lines(answers), lines(reading), lines(back)


TITLE = """<div class="cover">
<h1>کیا حق کی پہچان ثبوت کی محتاج ہے؟</h1>
<div class="sub">ریاضی اور جدید تحقیق کی روشنی میں</div>
<div>فکر: محمد عثمان جمیل بھٹی</div>
<div>تحریر: Claude</div>
<div class="note">Urdu reading draft. Picture IDs in small grey type are for
reviewers and will not be printed.</div>
</div>"""


def front_matter():
    body = split(os.path.join(ROOT, "ur", "front-matter.md"))[0]
    text = "\n".join(body)
    out = []
    for section in re.split(r"^## ", text, flags=re.M)[1:]:
        head, _, rest = section.partition("\n")
        if head.strip() == DEDICATION:
            out.append(f'<div class="dedication"><p>'
                       f'{inline(" ".join(rest.split()))}</p></div>')
        else:
            out.append(f'<div class="about"><h2>{inline(head.strip())}</h2>'
                       f'{convert(rest.split(chr(10)))}</div>')
    return "\n".join(out)


CSS = """
@page { size: A5; margin: 15mm 12mm 17mm 12mm; }
/* Nastaliq glyphs reach about 1 mm past the line box, at the start of a
   line (right) and its end (left), and Chrome clips them when printing.
   Pad every text block by 2 mm on both sides; the page margins above are
   2 mm narrower, so the text column keeps its width. */
p, h1, h2, h3, li, blockquote, figcaption, td, th, .dedication, .cover {
    padding-left: 2mm; padding-right: 2mm; }
@page front { margin: 0; }
.frontcover { page: front; width: 150mm; height: 209.5mm; margin: 0 -1mm;
              overflow: hidden; }
.frontcover img { width: 100%; height: 100%; object-fit: cover;
                  display: block; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { margin: 0; font-family: 'Noto Nastaliq Urdu', Georgia, serif; font-size: 11.5pt;
       line-height: 2.15; color: #1E2A44; background: #fff;
       text-align: right; }
h1 { font-size: 19pt; margin: 0 0 12pt; break-before: page;
     line-height: 2.4; }
h2 { font-size: 13.5pt; margin: 14pt 0 2pt; break-after: avoid;
     line-height: 2.3; }
p { margin: 0 0 6pt; text-align: justify; }
em { font-style: normal; }
ul, ol { margin: 0 0 8pt; padding-right: 18pt; padding-left: 0; }
li { margin-bottom: 3pt; }
code { font-size: 8pt; }
blockquote { margin: 8pt 12pt; padding: 4pt 12pt; border-right: 2pt solid
             #E2A01B; background: #FBF6EC; }
blockquote p { margin: 0; text-align: right; }
figure { margin: 8pt 0; text-align: center; break-inside: avoid; }
figure img { max-width: 100%; }
figcaption { font: 7pt Helvetica, Arial, sans-serif; color: #8a8f9c;
             direction: ltr; }
table { border-collapse: collapse; margin: 6pt auto; break-inside: avoid; }
th, td { border-bottom: 0.5pt solid #999; padding: 0 12pt;
         text-align: center; }
.cover { height: 170mm; display: flex; flex-direction: column;
         justify-content: center; text-align: center; }
.cover h1 { break-before: auto; font-size: 22pt; line-height: 2.6; }
.cover .sub { font-size: 13pt; margin: 4pt 0 24pt; }
.cover .note { font: 8pt Helvetica, Arial, sans-serif; color: #8a8f9c;
               margin-top: 30pt; direction: ltr; }
.dedication { height: 150mm; display: flex; align-items: center;
              justify-content: center; text-align: center;
              font-size: 13pt; break-before: page; padding: 0 12mm; }
.dedication p { text-align: center; }
.about { break-before: page; }
.about h2 { margin-top: 0; }
.back { break-before: page; }
.todo { height: 40mm; border: 1px dashed #1E2A44; }
"""


def main():
    os.makedirs(os.path.join(OUT, "ur"), exist_ok=True)
    cover = os.path.relpath(os.path.join(ROOT, "ur", "figures", "cover.png"),
                            os.path.join(OUT, "ur"))
    parts = [f'<div class="frontcover"><img src="{cover}"></div>', TITLE,
             front_matter()]
    answers, reading, back = [], [], []
    for path in sorted(glob.glob(os.path.join(ROOT, "ur", "0*.md"))):
        body, ans, rd, bk = split(path)
        parts.append(convert(body))
        title = next(l for l in body if l.startswith("# "))[2:]
        if any(l.strip() for l in ans):
            answers.append(f"<h2>{inline(title)}</h2>" + convert(ans))
        if any(l.strip() for l in rd):
            reading.append(convert([l for l in rd
                                    if l.startswith(("- ", "  "))
                                    or not l.strip()]))
        if any(l.strip() for l in bk):
            back.append(convert(bk))
    parts.append("<h1>جوابات</h1>" + "\n".join(answers))
    parts.append("<h1>مزید مطالعہ</h1>" + "\n".join(reading))
    parts.extend(f'<section class="back">{b}</section>' for b in back)
    doc = (f'<!DOCTYPE html><html lang="ur" dir="rtl"><head>'
           f'<meta charset="utf-8"><title>Haq ki Pehchan: Urdu draft</title>'
           f'<style>{CSS}</style></head><body>{"".join(parts)}'
           f'</body></html>')
    page = os.path.join(OUT, "ur", "book.html")
    with open(page, "w", encoding="utf-8") as f:
        f.write(doc)
    print("wrote", os.path.relpath(page, ROOT))
    if not os.path.exists(CHROME):
        return
    pdf = os.path.join(OUT, "haq-ki-pehchan-ur-draft.pdf")
    subprocess.run([CHROME, "--headless", "--disable-gpu",
                    "--no-pdf-header-footer", f"--print-to-pdf={pdf}",
                    "file://" + page], check=True, stderr=subprocess.DEVNULL)
    print("wrote", os.path.relpath(pdf, ROOT))


if __name__ == "__main__":
    main()
