import sys
from pathlib import Path
from pypdf import PdfWriter


def merge_pdfs(folder: Path, output_name: str = "merged.pdf") -> None:
    pdfs = sorted(folder.glob("*.pdf"), key=lambda p: p.name.lower())
    pdfs = [p for p in pdfs if p.name.lower() != output_name.lower()]

    if not pdfs:
        print(f"No PDF files found in {folder}")
        return

    writer = PdfWriter()
    for pdf in pdfs:
        print(f"Adding: {pdf.name}")
        writer.append(str(pdf))

    output_path = folder / output_name
    with open(output_path, "wb") as f:
        writer.write(f)
    writer.close()

    print(f"\nDone. Merged {len(pdfs)} files into {output_path}")


if __name__ == "__main__":
    # Use the folder given on the command line, or the current folder
    folder = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()
    merge_pdfs(folder)