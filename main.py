
import argparse
from pathlib import Path

from src.document_parser import parse_solution_document
from src.context_analyzer import analyze_solution
from src.markdown_generator import generate_markdown


def main():

    parser = argparse.ArgumentParser(
        description="Analyze a UDL solution document."
    )

    parser.add_argument(
        "--input",
        required=True,
        help="Path to the solution document"
    )

    args = parser.parse_args()

    project_directory = Path(__file__).resolve().parent

    document_path = Path(args.input)

    if not document_path.is_absolute():
        document_path = project_directory / document_path

    if not document_path.is_file():
        raise FileNotFoundError(
            f"Solution document not found: {document_path}"
        )

    output_directory = project_directory / "output"

    print("\n[1/3] Reading solution document...")
    extracted_data = parse_solution_document(document_path)

    print("[2/3] Analyzing solution context...")
    context = analyze_solution(extracted_data)

    print("[3/3] Generating Markdown...")
    output_path = generate_markdown(
        context,
        output_directory
    )

    print("\n========== COMPLETED ==========")
    print("Markdown generated successfully!")
    print("Output:", output_path)


if __name__ == "__main__":
    main()
