"""仅供主流程通过终审门槛后导入。只排版，不改稿，不发布。"""
from __future__ import annotations

import html
from html.parser import HTMLParser
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
from urllib.parse import urlsplit

__all__ = ["render"]
_AUTHOR = "JamesGCG"
_FORMAT = (
    "markdown-raw_html-raw_tex-raw_attribute-fenced_code_attributes-latex_macros"
    "-pandoc_title_block-yaml_metadata_block-bracketed_spans-native_divs-native_spans"
    "-markdown_in_html_blocks-link_attributes-header_attributes-inline_code_attributes"
    "-table_attributes-fenced_divs-citations+autolink_bare_uris"
)

_STYLE = """
@page {
  size: A4 portrait;
  margin: 20mm 18mm 19mm;
  @top-left {content: "JamesGCG     /     实验设计"; font: 8pt "Microsoft YaHei"; color: #486574}
  @bottom-left {content: "光致形变与降阻"; font: 8pt "Microsoft YaHei"; color: #486574}
  @bottom-right {content: counter(page) "  /  " counter(pages); font: 9pt Arial; color: #166c68}
}
@page :first { @top-left {content: none} }
* {box-sizing: border-box}
html { print-color-adjust: exact; -webkit-print-color-adjust: exact; }
body {margin: 0; color: #182f3c; font: 10.5pt/1.68 "Microsoft YaHei",sans-serif;
      line-break: strict; overflow-wrap: anywhere}
h1,h2,h3,h4,h5,h6 {line-height: 1.4; break-inside: avoid; break-after: avoid;
                    color: #143747; margin: 5mm 0 2mm}
h1 {font-size: 22pt; margin-top: 0; padding-top: 4mm; border-top: 4pt solid #14736f}
h1+p {color: #196c69; letter-spacing: 0.06em; margin: 2mm 0 7mm; font-size: 11pt}
h2 {font-size: 15pt; border-bottom: 0.7pt solid #abcbc8; padding-bottom: 1.5mm}
h3 {font-size: 12pt; color: #146865}
h4,h5,h6 {font-size: 10.5pt}
p,ul,ol,dl {margin: 1.8mm 0; orphans: 2; widows: 2}
ol,ul {padding-left: 1.45em}
li {padding-left: 0.12em; margin-bottom: 1mm}
li::marker {color: #14736f; font-weight: bold}
blockquote {margin: 3mm 0; padding: 1.5mm 3.5mm; border-left: 2.5pt solid #157b77;
            background: #edf6f5; break-inside: avoid}
table {width: 100%; margin: 3mm 0; font: 9.1pt/1.55 "Microsoft YaHei",sans-serif;
       border-collapse: collapse; table-layout: auto}
thead {display: table-header-group}
th {background: #183e50; color: white; text-align: left}
td,th {padding: 1.7mm 2mm; vertical-align: top; border-bottom: .45pt solid #d5e0e2}
tbody tr:nth-child(even) {background: #f0f6f7}
tr,pre,math,figcaption {break-inside: avoid}
caption {text-align: left; color: #496574; font-weight: bold; margin-bottom: 1.8mm}
td p,th p {margin: 0}
code,pre {font-family: Consolas, "Microsoft YaHei", monospace; font-size: 9.2pt;
          white-space: pre-wrap; overflow-wrap: anywhere; color: #154e5b}
pre {padding: 2.8mm; background: #f1f5f7}
a {color: #096a74; text-decoration: underline; text-underline-offset: 0.14em}
math {font-family: "Cambria Math", math}
math[display="block"] {margin: 3.5mm 0; font-size: 11.5pt}
p:has(> math[display="block"]) {break-inside: avoid}
/* Keep the selection summary, apparatus lists, equations and references legible on paper. */
table, li, p {break-inside: avoid}
p:has(+ p > math[display="block"]) {break-after: avoid}
table:first-of-type col:nth-child(1) {width:15% !important}
table:first-of-type col:nth-child(2) {width:47% !important}
table:first-of-type col:nth-child(3) {width:27% !important}
table:first-of-type col:nth-child(4) {width:11% !important}
table:nth-of-type(2) col:first-child {width:31% !important}
table:nth-of-type(2) col:not(:first-child) {width:23% !important}
table:nth-of-type(6) col:first-child {width:29% !important}
table:nth-of-type(6) col:last-child {width:38% !important}
table:nth-of-type(7) col:first-child {width:18% !important}
table:nth-of-type(7) col:last-child {width:49% !important}
table:nth-of-type(9) col:first-child {width:21% !important}
table:nth-of-type(9) col:last-child {width:79% !important}
table:nth-of-type(12) col:first-child {width:10% !important}
table:nth-of-type(12) col:nth-child(2) {width:50% !important}
table:nth-of-type(13) col:first-child {width:10% !important}
table:nth-of-type(13) col:nth-child(2) {width:20% !important}
table:nth-of-type(13) col:nth-child(3) {width:42% !important}
table:nth-of-type(2) td:not(:first-child), table:nth-of-type(13) td:last-child {text-align: right}
h2:nth-of-type(2), h2:nth-of-type(10), h2:last-of-type,
#中国大陆小批预算, #计量安全与工程条件 {break-before:page}
body > p:nth-of-type(7) {letter-spacing:-.015em; text-wrap:balance}
body > p:is(:nth-of-type(8),:nth-of-type(10),:nth-of-type(42),
            :nth-of-type(93),:nth-of-type(143),:nth-of-type(198),
            :nth-of-type(203)) {text-wrap:balance}
body > p:nth-of-type(90) {letter-spacing: .01em; text-wrap:balance}
body > p:is(:nth-of-type(35),:nth-of-type(77),:nth-of-type(78)),
table:is(:nth-of-type(6),:nth-of-type(8),:nth-of-type(11)) td {text-wrap:balance}
body > p:nth-of-type(2), #怎样决定下一步+p {
  border-left: 2.5pt solid #14736f; padding: 2mm 3mm; background: #edf6f5}
#怎样决定下一步 ~ p, #怎样决定下一步 ~ ul {
  font-size:11pt; line-height:1.85; margin:5mm 0}
#怎样决定下一步 ~ ul li {margin:3.5mm 0; text-wrap:balance}
#怎样决定下一步 ~ ul+p {border-top:.7pt solid #abcbc8; padding-top:5mm}
h2#参考文献与查证位置 ~ p {font:10.5pt/1.66 "Microsoft YaHei",sans-serif; margin:2.5mm 0}
hr {border: none; border-top: .6pt solid #adcacb; margin: 4mm 0}
.footnotes {font-size: 9pt}
"""


class _Check(HTMLParser):
    """审查 Pandoc 生成的片段，资源不嵌入，链接只作 PDF 注释。"""

    def __init__(self) -> None:
        super().__init__()
        self.titles: list[str] = []
        self.in_title = False
        self.urls: set[str] = set()

    def handle_starttag(self, tag, attrs):
        if tag in {"img", "image", "script", "iframe", "object", "embed", "base", "link",
                   "style", "video", "audio", "form", "source", "svg", "meta", "input"}:
            raise ValueError(f"不支持嵌入资源或活动内容 <{tag}>，请改用普通文献链接。")
        if tag == "h1":
            self.in_title = True
            self.titles.append("")
        for key, value in attrs:
            value = value or ""
            if key.startswith("on") or key in ("src", "srcset", "xlink:href", "data", "action"):
                raise ValueError("存在活动属性或外部资源。")
            if key == "style" and re.search(r"url\s*\(|@import", value, re.I):
                raise ValueError("样式不得引入外部资源。")
            if key == "href":
                if tag == "a" and value.startswith("#"):
                    continue
                parsed = urlsplit(value)
                if (tag != "a" or parsed.scheme not in ("https", "http")
                        or not parsed.hostname or parsed.username is not None
                        or any(ord(c) < 32 or c == "\\" for c in value)):
                    raise ValueError("文献只允许指向公开 HTTP(S) 网址或文内锚点。")
                self.urls.add(value)

    def handle_endtag(self, tag):
        if tag == "h1":
            self.in_title = False

    def handle_data(self, data):
        if self.in_title:
            self.titles[-1] += data


def _find_exe(*paths: Path) -> str:
    for candidate in paths:
        if candidate.is_file():
            return str(candidate.resolve())
    raise FileNotFoundError("未找到本机程序，请检查安装位置 " + " / ".join(map(str, paths)))


def _html(markdown: str, folder: Path) -> tuple[str, str, int]:
    # 仅清除文末独立一行的提交流程标记，源码全程作为数据经标准输入传递。
    markdown = re.sub(r"(?m)^[ \t]*<!--\s*END\s*-->\s*\Z", "", markdown)
    if "\ufffd" in markdown or "\x00" in markdown:
        raise ValueError("正文存在无法解码的字符。")
    pandoc = _find_exe(Path.home() / "AppData/Local/Pandoc/pandoc.exe",
                       Path(os.environ["LOCALAPPDATA"]) / "Pandoc/pandoc.exe",
                       Path(os.environ["ProgramFiles"]) / "Pandoc/pandoc.exe")
    run = subprocess.run(
        [pandoc, "--sandbox", "--fail-if-warnings", "--from=" + _FORMAT,
         "--to=html5", "--mathml", "--wrap=none"],
        input=markdown, capture_output=True, encoding="utf-8", cwd=folder, timeout=90,
    )
    if run.returncode:
        raise RuntimeError(f"Markdown 转换失败，请核对公式和表格。\n{run.stderr[-2000:]}")
    body = run.stdout.strip()
    check = _Check()
    check.feed(body)
    check.close()
    if len(check.titles) != 1 or not body.startswith("<h1") or not check.titles[0].strip():
        raise ValueError("首个正文块应为唯一的一级标题。")
    if _AUTHOR not in body.split("<h2", 1)[0]:
        raise ValueError("请在一级标题下署名 JamesGCG。")
    title = check.titles[0].strip()
    page = f"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'">
<meta name="author" content="{_AUTHOR}"><title>{html.escape(title)}</title>
<style>{_STYLE}</style></head><body>{body}</body></html>"""
    return page, title, len(check.urls)


def render(source: Path, pdf_path: Path) -> None:
    """将已批准的 UTF-8 Markdown 排成待人工逐页检查的 PDF。"""
    import pymupdf

    source, pdf_path = Path(source).resolve(strict=True), Path(pdf_path).absolute()
    if source.suffix.lower() != ".md" or pdf_path.suffix.lower() != ".pdf":
        raise ValueError("需要 Markdown 源文件和 PDF 输出路径。")
    browser = _find_exe(
        Path(os.environ["ProgramFiles"]) / "Google/Chrome/Application/chrome.exe",
        Path(os.environ.get("ProgramFiles(x86)", os.environ["ProgramFiles"]))
        / "Microsoft/Edge/Application/msedge.exe",
    )
    pdf_path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="gcg-print-", ignore_cleanup_errors=True) as tmp:
        folder = Path(tmp).resolve()
        page, title, nlinks = _html(source.read_text(encoding="utf-8-sig"), folder)
        document, printed = folder / "draft.html", folder / "print.pdf"
        document.write_text(page, encoding="utf-8")
        run = subprocess.run(
            [browser, "--headless", "--no-first-run", "--no-default-browser-check",
             "--disable-background-networking", "--disable-sync", "--disable-component-update",
             "--disable-extensions", "--host-resolver-rules=MAP * ~NOTFOUND",
             "--no-pdf-header-footer", "--user-data-dir=" + str(folder / "profile"),
             "--print-to-pdf=" + str(printed), document.as_uri()],
            cwd=folder, capture_output=True, timeout=150,
        )
        if run.returncode or not printed.is_file():
            raise RuntimeError("本机浏览器排版失败。\n" + run.stderr.decode("utf-8", "replace")[-1500:])
        target = folder / "check.pdf"
        with pymupdf.open(printed) as doc:
            if not len(doc):
                raise ValueError("排版后没有页面。")
            doc.set_metadata({**doc.metadata, "title": title, "author": _AUTHOR,
                              "subject": "光致形变与降阻实验设计"})
            doc.save(target, garbage=3, deflate=True)
        with pymupdf.open(target) as doc:
            if doc.metadata["author"] != _AUTHOR or _AUTHOR not in doc[0].get_text():
                raise ValueError("署名或 PDF 元数据缺失。")
            found = set()
            for number, sheet in enumerate(doc, 1):
                frame = sheet.rect + (0, 40, 0, -40)
                content = sheet.get_text(clip=frame).strip()
                if not content or "\ufffd" in content:
                    raise ValueError(f"第 {number} 页为空或有缺字，请重新检查。")
                found.update(x["uri"] for x in sheet.get_links() if x.get("uri"))
            if nlinks and not found:
                raise ValueError("文稿的外部文献链接未写入 PDF。")
        shutil.copyfile(target, pdf_path)
