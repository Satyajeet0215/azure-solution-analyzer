
import re


def normalize_label(label):
    """
    Normalize table labels by removing numbering
    and standardizing whitespace.
    """

    label = re.sub(r"^\s*\d+\s*[\).]\s*", "", label)

    return label.strip().lower()


def extract_table_fields(tables):
    """
    Convert solutioning table rows into
    structured key-value pairs.
    """

    fields = {}

    for table in tables:

        for row in table.get("rows", []):

            if len(row) < 2:
                continue

            label = normalize_label(row[0])
            value = row[1].strip()

            if label:
                fields[label] = value

    return fields


def extract_paragraph_information(paragraphs):
    """
    Identify derivation logic and filter information
    from document paragraphs.
    """

    derivation_logic = []
    paragraph_filters = []

    for paragraph in paragraphs:

        text = paragraph.strip()

        if text.lower().startswith("derivation logic:"):

            logic = text.split(":", 1)[1].strip()

            derivation_logic.append(logic)

        elif text.lower().startswith("filters:"):

            filters = text.split(":", 1)[1].strip()

            paragraph_filters.append(filters)

    return {
        "derivation_logic": derivation_logic,
        "filters": paragraph_filters
    }


def extract_filter_conditions(filter_texts):
    """
    Split semicolon-separated filter conditions
    and remove exact duplicates.
    """

    unique_filters = []
    seen = set()

    for filter_text in filter_texts:

        conditions = filter_text.split(";")

        for condition in conditions:

            condition = condition.strip()

            if not condition:
                continue

            normalized = condition.lower()

            if normalized not in seen:

                seen.add(normalized)
                unique_filters.append(condition)

    return unique_filters


def extract_source_tables(source_text):
    """
    Extract source table identifiers from the
    documented source tables field.
    """

    if not source_text:
        return []

    return re.findall(
        r"\b[A-Z][A-Z0-9_]*\b",
        source_text
    )


def analyze_solution(extracted_data):
    """
    Main context analyzer.

    Input:
        Output from document_parser.py

    Output:
        Structured solution context.
    """

    metadata = extracted_data.get("metadata", {})

    content = extracted_data.get("content", {})

    paragraphs = content.get("paragraphs", [])

    tables = content.get("tables", [])

    # Extract solutioning table information
    fields = extract_table_fields(tables)

    # Extract paragraph information
    paragraph_info = extract_paragraph_information(
        paragraphs
    )

    # Get filters from both table and paragraphs
    filter_texts = []

    table_filters = fields.get("filters")

    if table_filters:
        filter_texts.append(table_filters)

    filter_texts.extend(paragraph_info["filters"])

    filters = extract_filter_conditions(filter_texts)

    # Build structured context
    solution_context = {

        "work_item": {
            "id": metadata.get("work_item_id"),
            "variable_name": metadata.get("variable_name")
        },

        "variable_details": {
            "existing_variable": fields.get("existing variable"),
            "new_variable_name": fields.get("new variable name"),
            "aggregation_id": fields.get("aggregation id"),
            "destination_table": fields.get("destination table"),
            "impacted_variable_list": fields.get("impacted variable list")
        },

        "source_data": {
            "source_tables": extract_source_tables(
                fields.get("source tables", "")
            )
        },

        "business_logic": {
            "derivation_logic": paragraph_info["derivation_logic"]
        },

        "filters": filters,

        "original_fields": fields,

        "original_paragraphs": paragraphs

    }

    return solution_context
