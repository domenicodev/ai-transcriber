import os
from openai import OpenAI # pyright: ignore[reportMissingImports]
from dotenv import load_dotenv # pyright: ignore[reportMissingImports]

# Load environment variables from .env file
load_dotenv()

# 🔑 Setup OpenAI client configured for Gemini API
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    print("⚠️  WARNING: GEMINI_API_KEY not found in environment variables!")
    print("   Make sure you have a .env file with GEMINI_API_KEY=your_key")
else:
    print(f"✅ Gemini API key loaded (length: {len(api_key)} chars)")

# Configure OpenAI client to use Gemini API (official compatibility)
client = OpenAI(
    api_key=api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

# Prompt for finetuning a single transcription
FINETUNE_PROMPT = """
You will receive a raw transcript from an audio recording. 
Your task is to clean and improve it into a **professional, well-structured, and coherent text**.

### Instructions:
1. **Clean & Improve**
   - Remove filler words, repetitions, and speech artifacts
   - Fix grammar and sentence structure while preserving the original meaning
   - Keep the speaker's tone and style as much as possible

2. **Style & Tone**
   - Maintain a professional but engaging tone
   - Ensure the text flows naturally and could be read aloud
   - Keep technical terms and explanations clear

3. **Structure**
   - Organize into logical paragraphs
   - Add section headers where appropriate (use `## Header` style)
   - Ensure smooth transitions between topics

4. **Requirements**
   - Preserve all important information and concepts
   - Make the text comprehensive and detailed
   - Output should be lecture-ready and educational

Output format: **Markdown**.
"""

def finetune_transcription(raw_text: str) -> str:
    """
    Finetune a raw transcription using Gemini API through OpenAI client to clean and structure it.
    
    Args:
        raw_text (str): The raw transcription text to be finetuned
        
    Returns:
        str: The finetuned, cleaned, and structured text
    """
    print(f"🤖 Starting Gemini API call for finetuning (input length: {len(raw_text)} chars)...")
    
    try:
        response = client.chat.completions.create(
            model="gemini-2.0-flash",  # Using latest Gemini model
            messages=[
                {"role": "system", "content": FINETUNE_PROMPT},
                {"role": "user", "content": raw_text}
            ],
            temperature=0.7
        )
        
        result = response.choices[0].message.content
        print(f"✅ Gemini API call successful (output length: {len(result)} chars)")
        return result
    except Exception as e:
        print(f"❌ Error during finetuning: {e}")
        print(f"🔄 Returning original text as fallback")
        return raw_text  # Return original text if finetuning fails
