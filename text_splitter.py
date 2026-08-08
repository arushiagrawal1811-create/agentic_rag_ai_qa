from langchain_text_splitters import RecursiveCharacterTextSplitter
import os
output_folder="output"
splitter=RecursiveCharacterTextSplitter(chunk_size=500,chunk_overlap=100)
def get_chunks():
    all_chunks=[]
    for file in os.listdir(output_folder):
        if file.endswith(".txt"):
            txt_path=os.path.join(output_folder,file)
            with open(txt_path,"r",encoding="utf-8")as f:
                 text=f.read()
            chunks=splitter.split_text(text)
            print(f"\n===={file}====")
            for chunk in chunks:
                all_chunks.append({
                    "document":file,
                    "text":chunk
                })
    return all_chunks