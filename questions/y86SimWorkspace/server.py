from pathlib import Path

import lxml.html


def render(data, html):
    if data["panel"] != "question":
        return html

    reference_path = (
        Path(data["options"]["client_files_course_path"]) / "y86" / "index.html"
    )
    reference = lxml.html.document_fromstring(reference_path.read_text(encoding="utf-8"))
    body = reference.body
    # Embed only the body contents, excluding the standalone page's head and wrappers.
    return html + (body.text or "") + "".join(
        lxml.html.tostring(child, encoding="unicode") for child in body
    )
