import PyPDF2

def modify_pdf(input_file, output_file):
    try:
        # Open the PDF in read-binary mode
        with open(input_file, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            text = ""
            for page in reader.pages:
                if page.extract_text():
                    text += page.extract_text() + "\n"
        
        if not text.strip():
            print("Warning: No text was extracted from the PDF. It might be scanned or empty.")
            return
        
        # Modify the text (convert to uppercase)
        modified_text = text.upper()
        
        # Write the modified text to a new file
        with open(output_file, 'w', encoding='utf-8') as file:
            file.write(modified_text)
        
        print(f"✅ Modified content extracted from '{input_file}' and saved to '{output_file}'")
    
    except FileNotFoundError:
        print(f"❌ Error: The file '{input_file}' does not exist.")
    except PermissionError:
        print(f"❌ Error: Permission denied for '{input_file}'.")
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")


# Run the function with cv.pdf
modify_pdf('cv.pdf', 'modified_cv.txt')
