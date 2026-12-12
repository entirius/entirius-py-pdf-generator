# Changelog

All notable changes to this project are documented in this file.
The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.0.1] - 2026-12-12

### Security

- Dropped the `PyPDF2` dependency: the package is abandoned and has an unfixed advisory (PYSEC-2026-1835, infinite
  loop on a crafted PDF). The code never imported it, so the public API and the generated PDFs do not change. Code that
  relied on getting `PyPDF2` through this package should depend on its successor `pypdf` directly.
- Lock bumps of the development tools with open advisories: filelock, virtualenv.

### Fixed

- The PDF generation test passed an empty image path and needed the Ubuntu Mono font, so it failed where LaTeX is
  installed. It now renders a real image with the default engine (`pdflatex`) and font, and reads the PDF back with
  `pypdf` (test dependency): page count, page size and text.

## [2.0.0] - 2026-07-03

Initial public release.

### Added

- `PDFGenerator` — renders a PDF from a JSON document description (headings, text, images, lines)
  via `pylatex` and a LaTeX engine (`xelatex`/`pdflatex`).
- Toolchain: uv (env + lock), ruff (lint + format), hatchling (build), pytest;
  MPL-2.0 with per-file headers; pre-commit + CI (lint, test, secret-scan).
