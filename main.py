import os
from modules.document_processor import ArabicAcademicProcessor

def main():
    print("Initializing U-ROS Data Ingestion Pipeline...")
    
    processor = ArabicAcademicProcessor(max_chunk_words=500, overlap_ratio=0.10)
    pdf_dir = "sample_papers"
    test_pdf = os.path.join(pdf_dir, "test_research.pdf")
    
    if not os.path.exists(test_pdf):
        print(f"ERROR: File '{test_pdf}' not found.")
        return

    print(f"Processing document: {test_pdf}")
    chunks = processor.process_pipeline(test_pdf)
    
    print(f"Total chunks generated: {len(chunks)}")
    
    # --- التحديث الهندسي: تفريغ البيانات في ملف لتجاوز أخطاء ترميز الشاشة ---
    output_file = "extracted_chunks_log.txt"
    try:
        with open(output_file, "w", encoding="utf-8") as f:
            for i, chunk in enumerate(chunks):
                f.write(f"--- Chunk {i+1} ---\n")
                f.write(chunk + "\n\n")
        print(f"SUCCESS: All chunks have been saved securely to '{output_file}'.")
        print("ACTION REQUIRED: Open the text file in Notepad or VS Code to verify the Arabic text.")
    except Exception as e:
        print(f"Failed to write log file: {str(e)}")

if __name__ == "__main__":
    main()