from fastapi import FastAPI, UploadFile, File, Form
import uvicorn
import os
from typing import List, Union
from lib import transcriber

app = FastAPI()

@app.post("/transcribe")
async def transcribe_endpoint(
    files: Union[UploadFile, List[UploadFile]] = File(...),
    model: str = Form("small"),
    finetune: bool = Form(False)
):
    temp_files = []
    results = []
    
    # Ensure files is always a list
    if isinstance(files, UploadFile):
        files = [files]
    
    try:
        # Save all files temporarily and transcribe each one
        for file in files:
            temp_file = f"temp_{file.filename}"
            temp_files.append(temp_file)
            
            with open(temp_file, "wb") as f:
                f.write(await file.read())
            
            # Transcribe each file individually (always save to raw)
            result = transcriber.transcribe(temp_file, model, save_file=True, finetune=False)
            results.append({
                "filename": file.filename,
                "text": result["text"],
                "segments": result["segments"]
            })
        
        # If finetune is enabled, combine all transcriptions
        if finetune:
            combined_text = transcriber.combine_and_finetune_multiple(results)
            return {
                "individual_results": results,
                "combined_finetuned_text": combined_text,
                "finetuned": True,
                "files_processed": len(files)
            }
        else:
            return {
                "results": results,
                "finetuned": False,
                "files_processed": len(files)
            }
    
    finally:
        # Clean up temporary files
        for temp_file in temp_files:
            if os.path.exists(temp_file):
                os.remove(temp_file)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
