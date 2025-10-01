import whisper
import os
from lib import colors
from lib.finetune import finetune_transcription

def transcribe(audio_file, _model, save_file: bool = True, finetune: bool = False):
    model = whisper.load_model(_model)

    print(f"🎧 Transcribing {colors.CYAN}{audio_file.replace('temp_', '')}{colors.RESET} using model: {colors.CYAN}{_model}{colors.RESET} ...")
    result = model.transcribe(audio_file, fp16=False)  # forza float32
    print(f"✅ Transcription Complete!")

    # Get the base filename without temp_ prefix and extension
    base_filename = audio_file.rsplit('temp_', 1)[1].rsplit('.', 1)[0]
    
    if finetune:
        print(f"🔧 Finetuning transcription...")
        finetuned_text = finetune_transcription(result["text"])
        result["text"] = finetuned_text
        print(f"✅ Finetuning Complete!")
        
        if save_file:
            # Ensure transcriptions directory exists
            os.makedirs("./transcriptions", exist_ok=True)
            # Save finetuned files directly in transcriptions/ folder
            output_file = f"./transcriptions/{base_filename}.txt"
            with open(output_file, "w", encoding="utf-8") as f:
                f.write(finetuned_text)
            print(f"Finetuned Transcription Saved in {output_file}\n")
    else:
        if save_file:
            # Ensure transcriptions/raw directory exists
            os.makedirs("./transcriptions/raw", exist_ok=True)
            # Save raw transcriptions in transcriptions/raw/ folder
            output_file = f"./transcriptions/raw/{base_filename}.txt"
            with open(output_file, "w", encoding="utf-8") as f:
                f.write(result["text"])
            print(f"Raw Transcription Saved in {output_file}\n")

    return result

def combine_and_finetune_multiple(results):
    """
    Combine multiple transcription results and finetune them into a single summary.
    
    Args:
        results: List of transcription results with filename, text, and segments
        
    Returns:
        str: The combined and finetuned text
    """
    print(f"🔄 Starting combine_and_finetune_multiple with {len(results)} files...")
    
    # Create combined text with separators
    combined_parts = []
    filenames = []
    
    for i, result in enumerate(results):
        filename = result["filename"]
        text = result["text"]
        filenames.append(filename.rsplit('.', 1)[0])  # Remove extension
        
        print(f"📄 Processing file {i+1}: {filename} (text length: {len(text)} chars)")
        
        if i == 0:
            combined_parts.append(text)
        else:
            combined_parts.append(f"\n\n-- The other speech --\n\n{text}")
    
    combined_text = "".join(combined_parts)
    print(f"📝 Combined text length: {len(combined_text)} characters")
    
    print(f"🔧 Finetuning combined transcription from {len(results)} files...")
    try:
        finetuned_text = finetune_transcription(combined_text)
        print(f"✅ Combined Finetuning Complete! Output length: {len(finetuned_text)} chars")
    except Exception as e:
        print(f"❌ Error during finetuning: {e}")
        finetuned_text = combined_text  # Fallback to combined text
    
    # Create summary filename: file1_name+...+filen_name.summary.md
    summary_filename = "+".join(filenames) + ".summary.md"
    output_file = f"./transcriptions/{summary_filename}"
    
    print(f"💾 Saving to: {output_file}")
    
    # Ensure transcriptions directory exists
    os.makedirs("./transcriptions", exist_ok=True)
    
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(finetuned_text)
    
    print(f"✅ Combined Summary Saved in {output_file}\n")
    
    return finetuned_text
