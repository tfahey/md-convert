from markitdown import MarkItDown
import os

def convert_doc_to_md(input_file, output_file):
    """
    Converts a .doc/.docx file to a Markdown file using MarkItDown.
    """
    md = MarkItDown()
    
    # Check if the input file exists
    if not os.path.exists(input_file):
        print(f"Error: Input file not found at {input_file}")
        return

    try:
        # Convert the document
        result = md.convert(input_file)
        content = result.text_content

        # Save the result to an output file
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Successfully converted '{input_file}' to '{output_file}'")

    except Exception as e:
        print(f"An error occurred during conversion: {e}")

# Example usage:
# Make sure to replace 'your_document.doc' with the actual path to your file.
# Note: It works best with .docx files. For older .doc files, consider converting them to .docx first.
input_doc = 'your_document.docx' 
output_md = 'output_document.md'

convert_doc_to_md(input_doc, output_md)
