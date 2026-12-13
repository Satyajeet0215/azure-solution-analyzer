
import re
from pathlib import Path
from docx import Document


def extract_filename_metadata(file_path):
    """
    Extract Work Item ID and variable name
    from the solution document filename.

    Expected format:
    UD_UD<story_number>_<variable_name>.docx
    """

    filename = Path(file_path).name

    pattern = (
        r"^UD_UD(?P<work_item_id>\d+)_"
        r"(?P<variable_name>.+)\.docx$"
    )

    match = re.match(pattern, filename, re.IGNORECASE)

    if not match:
        raise ValueError(
            f"Invalid solution document filename: {filename}"
        )

    return {
        "work_item_id": match.group("work_item_id"),
        "variable_name": match.group("variable_name")
    }


def extract_docx_content(file_path):
    """
    Extract paragraphs and tables from a DOCX document.
    """

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(
            f"Document not found: {file_path}"
        )

    document = Document(file_path)

    extracted_data = {
        "paragraphs": [],
        "tables": []
    }

    # Extract paragraphs
    for paragraph in document.paragraphs:

        text = paragraph.text.strip()

        if text:
            extracted_data["paragraphs"].append(text)

    # Extract tables
    for table_index, table in enumerate(document.tables, start=1):

        table_data = []

        for row in table.rows:

            cells = [
                cell.text.strip()
                for cell in row.cells
            ]

            table_data.append(cells)

        extracted_data["tables"].append({
            "table_number": table_index,
            "rows": table_data
        })

    return extracted_data


def parse_solution_document(file_path):
    """
    Main parser function.
    Combines filename metadata and document content.
    """

    metadata = extract_filename_metadata(file_path)

    content = extract_docx_content(file_path)

    return {
        "metadata": metadata,
        "content": content
    }
