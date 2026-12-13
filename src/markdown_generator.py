
from pathlib import Path


def clean_value(value):
    """Convert missing values into readable text."""
    if value is None or str(value).strip() == "":
        return "Not specified"

    return str(value).strip()


def create_markdown(context):
    """
    Convert structured solution context into Markdown.
    """

    work_item = context.get("work_item", {})
    variable = context.get("variable_details", {})
    source_data = context.get("source_data", {})
    business_logic = context.get("business_logic", {})

    work_item_id = clean_value(work_item.get("id"))
    variable_name = clean_value(
        work_item.get("variable_name")
    )

    source_tables = source_data.get("source_tables", [])
    derivation_logic = business_logic.get(
        "derivation_logic", []
    )
    filters = context.get("filters", [])

    lines = []

    # Title
    lines.extend([
        f"# {variable_name}",
        "",
        f"**Work Item ID:** {work_item_id}",
        "",
        "---",
        "",
        "## 1. Variable Details",
        "",
        "| Attribute | Value |",
        "|---|---|",
        f"| Existing Variable | {clean_value(variable.get('existing_variable'))} |",
        f"| New Variable Name | {clean_value(variable.get('new_variable_name'))} |",
        f"| Aggregation ID | {clean_value(variable.get('aggregation_id'))} |",
        f"| Destination Table | {clean_value(variable.get('destination_table'))} |",
        f"| Impacted Variable List | {clean_value(variable.get('impacted_variable_list'))} |",
        "",
        "## 2. Source Data",
        ""
    ])

    # Source tables
    if source_tables:
        lines.append(
            "**Source Tables:** " + ", ".join(source_tables)
        )
    else:
        lines.append("Source tables: Not specified")

    lines.extend([
        "",
        "## 3. Business Logic",
        ""
    ])

    # Derivation logic
    if derivation_logic:
        for logic in derivation_logic:
            lines.extend([logic, ""])
    else:
        lines.extend(["Not specified in the source document.", ""])

    # Filters
    lines.extend([
        "## 4. Filters",
        ""
    ])

    if filters:
        for condition in filters:
            lines.append(f"- `{condition}`")
    else:
        lines.append("No filters specified.")

    # SQL logic
    lines.extend([
        "",
        "## 5. SQL Logic",
        "",
        "Not specified in the source document.",
        "",
        "## 6. Original Solutioning Information",
        ""
    ])

    # Preserve original fields
    original_fields = context.get("original_fields", {})

    if original_fields:
        lines.extend([
            "| Field | Original Value |",
            "|---|---|"
        ])

        for field, value in original_fields.items():
            field = str(field).replace("|", "\\|")
            value = clean_value(value).replace("|", "\\|")

            lines.append(f"| {field} | {value} |")

    # Preserve original paragraphs
    original_paragraphs = context.get(
        "original_paragraphs", []
    )

    lines.extend([
        "",
        "## 7. Original Document Content",
        ""
    ])

    if original_paragraphs:
        for paragraph in original_paragraphs:
            lines.extend([paragraph, ""])
    else:
        lines.append("No paragraphs extracted.")

    return "\n".join(lines)


def generate_markdown(context, output_directory):
    """
    Generate and save a Markdown file.
    """

    work_item = context.get("work_item", {})

    work_item_id = clean_value(work_item.get("id"))
    variable_name = clean_value(
        work_item.get("variable_name")
    )

    # Sanitize filename components
    safe_variable = "".join(
        char if char.isalnum() or char in "_-"
        else "_"
        for char in variable_name
    )

    filename = f"UD_{work_item_id}_{safe_variable}.md"

    output_directory = Path(output_directory)
    output_directory.mkdir(
        parents=True,
        exist_ok=True
    )

    output_path = output_directory / filename

    markdown_content = create_markdown(context)

    output_path.write_text(
        markdown_content,
        encoding="utf-8"
    )

    return output_path
