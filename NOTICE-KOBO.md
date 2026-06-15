# epubcheck-kobo — unofficial Kobo/RMSDK-aware fork of EPUBCheck

**This is an unofficial fork of [W3C EPUBCheck](https://github.com/w3c/epubcheck).
It is NOT affiliated with, endorsed by, or supported by the EPUBCheck project,
the W3C, the DAISY Consortium, the IDPF, or Adobe.** For the official validator,
use upstream EPUBCheck. EPUBCheck is licensed BSD-3-Clause; that license and all
upstream copyright notices are retained (see `LICENSE.txt`). Per the BSD
no-endorsement clause, this fork is distributed under the distinct name
`epubcheck-kobo`.

## What this fork adds

Three **WARNING/USAGE** messages that flag valid EPUB3 CSS which nonetheless
breaks on Kobo e-readers and Adobe Digital Editions (the legacy Adobe RMSDK
rendering engine). These are *reading-system compatibility* hints, not EPUB
spec-conformance errors — which is exactly why upstream EPUBCheck does not (and
by policy will not) report them.

| ID | Severity | Flags |
|----|----------|-------|
| `KOBO-001` | WARNING | `calc()` / `min()` / `max()` / `clamp()` / `var()` / `env()` in a CSS value — legacy RMSDK can't parse these and discards the **entire** stylesheet (or refuses to open the book). |
| `KOBO-002` | WARNING | A viewport unit (`vw`/`vh`/`vmin`/`vmax`) in a `margin` property — verified to crash Kobo to a blank screen. |
| `KOBO-003` | USAGE | An empty `@media` / `@supports` block — crashes some legacy RMSDK builds. |

Base version: **EPUBCheck 4.2.6** (the last Java-8 release, and the version Kobo
itself runs). All additions are confined to:

- `src/main/java/com/adobe/epubcheck/css/CSSHandler.java` (the detection)
- `src/main/java/com/adobe/epubcheck/messages/MessageId.java` (new ids)
- `src/main/java/com/adobe/epubcheck/messages/DefaultSeverities.java` (severities)
- `src/main/resources/com/adobe/epubcheck/messages/MessageBundle.properties` (text)

## Build & run

Requires a JDK 8+ and Maven:

```
mvn -DskipTests clean package
java -jar target/epubcheck.jar your-book.epub
```

Tune or silence the new checks per workflow with EPUBCheck's standard
`--customMessages` severity-override file (the `KOBO-00x` ids are remappable like
any built-in id).

## Relationship to kobofix

These checks mirror the `KOBO-*` rules in the standalone
[kobofix](https://github.com/dmang-dev/kobofix) tool, which can additionally
*auto-fix* the issues and runs with no Java toolchain. Most users want kobofix;
this fork exists for pipelines that need the warnings emitted inside EPUBCheck's
own report stream.
