# 🎧 AI Audio Transcriber

An intelligent system for transcribing audio files and automatically improving text using AI.

## ✨ Features

- 🎵 **Audio transcription** with Whisper AI (supports all common audio formats)
- 🤖 **Automatic text enhancement** with Gemini AI
- 📁 **Smart file organization** (raw + enhanced versions)
- 🖥️ **Dual interface**: CLI and REST API
- 📊 **Batch processing**: process multiple files simultaneously

## 🚀 Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/ai-transcriber
cd ai-transcriber
```

2. **Install dependencies**
```bash
pip install whisper fastapi uvicorn openai python-dotenv
```

3. **Configure API keys**
```bash
# Create a .env file
echo "GEMINI_API_KEY=your_gemini_api_key_here" > .env
```

## 💻 Usage

### CLI (Command Line Interface)
```bash
python cli.py
# Enter the audio file name
# Choose model (tiny/small/medium)
```

### API Server
```bash
# Start the server
python http_server.py

# Server will be available at http://localhost:8000
```

#### 📮 API Testing with Postman (Recommended)

**Endpoint**: `POST http://localhost:8000/transcribe`

**Form Data**:
- `files`: Your audio file(s) (mp3, wav, m4a, etc.)
- `model`: `tiny` | `small` | `medium` (default: small)
- `finetune`: `true` | `false` (default: false)

**Example cURL**:
```bash
curl -X POST "http://localhost:8000/transcribe" \
  -F "files=@audio.mp3" \
  -F "model=medium" \
  -F "finetune=true"
```

**💡 Pro Tip**: Use Postman for easier testing - it provides a clean interface for file uploads and form data!

## 📂 Output Structure

```
transcriptions/
├── raw/                          # Raw transcriptions
│   └── audio_file.txt
└── audio_file.summary.md         # Enhanced versions (markdown)
```

## 🛠️ How It Works

1. **Transcription**: Whisper AI converts audio to text
2. **Enhancement**: Gemini AI cleans and structures the text
3. **Organization**: Saves both raw and enhanced versions
4. **Output**: Professional markdown ready for reading

## 📋 Requirements

- Python 3.8+
- Google Gemini API key
- Disk space for Whisper models (downloaded automatically)

## 🔧 Advanced Configuration

### Available Whisper Models:
- `tiny`: Fast, less accurate
- `small`: Balanced (recommended)
- `medium`: More accurate, slower

### Environment Variables:
```bash
GEMINI_API_KEY=your_api_key_here
```

## 📖 Examples

### Single transcription with enhancement
```python
from lib import transcriber
result = transcriber.transcribe("audio.mp3", "medium", finetune=True)
```

### Batch processing via API
```bash
curl -X POST "http://localhost:8000/transcribe" \
  -F "files=@lecture1.mp3" \
  -F "files=@lecture2.mp3" \
  -F "finetune=true"
```

### Response Format
```json
{
  "results": [
    {
      "filename": "audio.mp3",
      "text": "Enhanced transcription text...",
      "segments": [...]
    }
  ],
  "finetuned": true,
  "files_processed": 1
}
```

## 🧪 Testing

**Recommended**: Use **Postman** for API testing
- Import the collection or manually create requests
- Easy file upload interface
- Clean response visualization
- Perfect for testing batch processing
