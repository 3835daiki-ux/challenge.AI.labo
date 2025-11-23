#!/usr/bin/env python3
import sys

try:
    import PyPDF2
    
    pdf_path = sys.argv[1]
    
    with open(pdf_path, 'rb') as file:
        pdf_reader = PyPDF2.PdfReader(file)
        
        print(f"Total pages: {len(pdf_reader.pages)}\n")
        print("="*80)
        
        for page_num, page in enumerate(pdf_reader.pages, 1):
            print(f"\n--- Page {page_num} ---\n")
            text = page.extract_text()
            print(text)
            print("\n")
            
except ImportError:
    print("PyPDF2 is not installed. Trying to install...")
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "PyPDF2"])
    print("PyPDF2 installed. Please run the script again.")
except Exception as e:
    print(f"Error: {e}")
    sys.exit(1)
