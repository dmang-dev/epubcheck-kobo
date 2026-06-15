#!/usr/bin/env python3
"""Generate a minimal, spec-valid EPUB3 whose CSS trips the KOBO checks.
Used by CI to prove the patched validator emits KOBO-001/002/003."""
import sys
import zipfile

out = sys.argv[1] if len(sys.argv) > 1 else "kobo-smoke.epub"

CONTAINER = """<?xml version="1.0" encoding="utf-8"?>
<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">
  <rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles>
</container>
"""
OPF = """<?xml version="1.0" encoding="utf-8"?>
<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="bookid">
  <metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
    <dc:identifier id="bookid">urn:uuid:550e8400-e29b-41d4-a716-446655440000</dc:identifier>
    <dc:title>kobo smoke</dc:title>
    <dc:language>en</dc:language>
    <meta property="dcterms:modified">2026-01-01T00:00:00Z</meta>
  </metadata>
  <manifest>
    <item id="css" href="s.css" media-type="text/css"/>
    <item id="c" href="c.xhtml" media-type="application/xhtml+xml"/>
    <item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>
  </manifest>
  <spine><itemref idref="c"/></spine>
</package>
"""
NAV = """<?xml version="1.0" encoding="utf-8"?>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops">
<head><title>nav</title></head>
<body><nav epub:type="toc"><ol><li><a href="c.xhtml">Start</a></li></ol></nav></body>
</html>
"""
XHTML = """<?xml version="1.0" encoding="utf-8"?>
<html xmlns="http://www.w3.org/1999/xhtml">
<head><title>c</title><link rel="stylesheet" type="text/css" href="s.css"/></head>
<body><p class="x">hi</p></body>
</html>
"""
# calc() -> KOBO-001 ; 50vh in margin -> KOBO-002 ; empty @media -> KOBO-003 (USAGE)
CSS = ".x { width: calc(100% - 10px); margin: 50vh 0 0 0; }\n@media print { }\n"

with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    zi = zipfile.ZipInfo("mimetype")
    zi.compress_type = zipfile.ZIP_STORED
    z.writestr(zi, "application/epub+zip")
    z.writestr("META-INF/container.xml", CONTAINER)
    z.writestr("OEBPS/content.opf", OPF)
    z.writestr("OEBPS/nav.xhtml", NAV)
    z.writestr("OEBPS/c.xhtml", XHTML)
    z.writestr("OEBPS/s.css", CSS)
print("wrote", out)
