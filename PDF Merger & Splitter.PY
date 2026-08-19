from PyPDF2 import PdfMerger, PdfReader
import os


def merge_pdfs():
    files = input("Enter PDF file names separated by commas: ").split(",")

    merger = PdfMerger()

    for file in files:
        file = file.strip()

        if os.path.exists(file) and file.lower().endswith(".pdf"):
            merger.append(file)
        else:
            print(f"File not found or invalid PDF: {file}")

    output = input("Enter output PDF name (example: merged.pdf): ")

    merger.write(output)
    merger.close()

    print(f"\nPDFs merged successfully into: {output}")


def split_pdf():
    file = input("Enter PDF file name: ")

    if not os.path.exists(file):
        print("File not found!")
        return

    reader = PdfReader(file)

    output_folder = "split_pages"
    os.makedirs(output_folder, exist_ok=True)

    for i, page in enumerate(reader.pages):
        writer = PdfMerger()

        # Create a temporary single-page PDF
        from PyPDF2 import PdfWriter

        page_writer = PdfWriter()
        page_writer.add_page(page)

        output_file = os.path.join(
            output_folder,
            f"page_{i + 1}.pdf"
        )

        with open(output_file, "wb") as f:
            page_writer.write(f)

    print(f"\nPDF split successfully!")
    print(f"Pages saved in: {output_folder}")


def main():
    while True:
        print("\n===== PDF Merger & Splitter =====")
        print("1. Merge PDFs")
        print("2. Split PDF")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            merge_pdfs()

        elif choice == "2":
            split_pdf()

        elif choice == "3":
            print("Thank you!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()