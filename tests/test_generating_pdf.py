# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.

import base64
import shutil

import pytest
from pypdf import PdfReader

from pdf_generator.worker.latex import PDFGenerator

# PDF generation shells out to a LaTeX engine (pdflatex); skip where it is not installed
# (e.g. CI) — the generation path is exercised locally by developers who have LaTeX.
pytestmark = pytest.mark.skipif(
    shutil.which("pdflatex") is None,
    reason="pdflatex (LaTeX) not installed",
)

PNG_1X1 = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg=="
)
LETTER_PT = (612, 792)


def test_creating_pdf(tmp_path):
    out_file = tmp_path / "test"
    image = tmp_path / "image.png"
    image.write_bytes(PNG_1X1)
    json_data = {
        "geometry_options": {"margin": "0.7in", "includeheadfoot": True},
        "document_info": {},
        "document_contents": [
            {"type": "top_line", "extra": {"width": "1pt", "color": "black"}, "position": "center"},
            {"type": "fill_line", "multiplier": 1},
            {"type": "h1", "content": "Sample document", "extra": {"numbering": False}, "position": "center"},
            {"type": "text", "data_variable": "text1", "position": "left"},
            {"type": "image", "data_variable": "image1", "extra": {"width": "3cm"}, "foot": "L"},
            {"type": "new_page"},
            {"type": "text", "content": "Second page", "position": "left"},
        ],
    }
    pdf_generator = PDFGenerator(
        in_out_file=str(out_file),
        json_data=json_data,
        document_variables={"text1": "Unicode sample ŚŁÓŻ łśćńżźćąę", "image1": str(image)},
    )
    pdf_generator.generate_pdf()

    pages = PdfReader(f"{out_file}.pdf").pages
    assert len(pages) == 2
    assert (round(pages[0].mediabox.width), round(pages[0].mediabox.height)) == LETTER_PT
    assert "Sample document" in pages[0].extract_text()
    assert "Unicode sample ŚŁÓŻ łśćńżźćąę" in pages[0].extract_text()
    assert "Second page" in pages[1].extract_text()
