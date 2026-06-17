# Language Translation Tool 🌍

A modern, user-friendly desktop application for translating text between 20+ languages with text-to-speech support. Built with Python and Tkinter for a clean, intuitive interface.

## Features ✨

- **Multi-language Translation**: Translate between 20+ languages including English, Hindi, Bengali, Spanish, French, German, Chinese, Japanese, and more
- **Auto-Detection**: Automatically detect the source language
- **Text-to-Speech**: Listen to the translated text with natural pronunciation
- **Copy to Clipboard**: One-click copy of translated text
- **Word Highlighting**: Visual highlighting of each word during speech playback
- **User-Friendly GUI**: Modern, responsive interface with a clean design
- **Error Handling**: Comprehensive error messages and input validation
- **Clear Function**: Quick clearing of input and output text

## Supported Languages 🗣️

- English
- Hindi
- Bengali
- Spanish
- French
- German
- Italian
- Portuguese
- Russian
- Japanese
- Korean
- Chinese (Simplified)
- Arabic
- Urdu
- Tamil
- Telugu
- Marathi
- Gujarati
- Punjabi
- Plus Auto-Detection

## Requirements 📋

### System Requirements
- Python 3.7 or higher
- Windows, macOS, or Linux
- Internet connection (for translation and text-to-speech services)

### Python Dependencies
- `tkinter` - GUI framework (usually included with Python)
- `deep-translator` - Translation API wrapper
- `gTTS` - Google Text-to-Speech
- `playsound` - Audio playback functionality

## Installation 🚀

### 1. Clone or Download the Project
```bash
git clone <repository-url>
cd Language\ Translator
```

### 2. Create a Virtual Environment (Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

The `requirements.txt` file includes:
```
deep-translator
gTTS
playsound==1.2.2
```

## Usage 📖

### Running the Application
```bash
python main.py
```

### How to Use
1. **Enter Text**: Type or paste the text you want to translate in the left input box
2. **Select Languages**: 
   - Choose the source language (or use "Auto Detect")
   - Choose the target language
3. **Translate**: Click the "Translate" button
4. **Copy**: Click "Copy" to copy the translated text to your clipboard
5. **Speak**: Click "Speak" to hear the translation with text-to-speech
6. **Clear**: Click "Clear" to reset both input and output fields

### Keyboard Shortcuts
- Note: Use the mouse and on-screen buttons for all interactions

## Troubleshooting 🔧

### Issue: Module Not Found Error
**Solution**: Make sure you have installed all dependencies:
```bash
pip install -r requirements.txt
```

### Issue: No Audio Output (Speak Function)
**Solution**: 
- Check your system volume
- Ensure you have an internet connection (gTTS requires it)
- Try a different language
- Check your audio device is properly connected

### Issue: Translation Not Working
**Solution**:
- Check your internet connection
- Verify the selected languages are different
- Ensure the input text is not empty
- Try again in a few moments (API rate limiting)

### Issue: Cannot Find playsound Library
**Solution**: On some systems, you may need to install additional audio libraries:
```bash
# Linux
sudo apt-get install python3-tk python3-dev portaudio19-dev

# macOS
brew install portaudio
```

## Project Structure 📁

```
Language Translator/
├── main.py              # Main application file
├── requirements.txt     # Python dependencies
├── README.md            # This file
└── venv/               # Virtual environment (after installation)
```

## Technical Details 🛠️

- **GUI Framework**: tkinter (built-in Python library)
- **Translation Engine**: Google Translate (via deep-translator)
- **TTS Engine**: Google Text-to-Speech (gTTS)
- **Audio Playback**: playsound library
- **Language Support**: 20+ languages with ISO 639-1 language codes

## Limitations ⚠️

- Requires active internet connection for translation and text-to-speech
- Rate limiting may apply if making many requests in a short time
- Character length limitations may apply to some text
- Text-to-speech quality depends on internet connection

## Future Enhancements 🚀

Potential improvements could include:
- Offline translation support
- History of translations
- Favorites/bookmarks feature
- File upload and batch translation
- Theme customization (dark mode, etc.)
- Keyboard shortcuts
- Translation API selection (choose between Google, Bing, etc.)

## License 📄

This project is provided as-is for educational and personal use.

## Contributing 🤝

Feel free to fork, modify, and improve this project. If you have suggestions or improvements, please share them!

## Support 💬

If you encounter any issues or have questions:
1. Check the Troubleshooting section
2. Verify all dependencies are installed
3. Ensure you have a stable internet connection
4. Check that your Python version is 3.7 or higher

---

**Happy Translating!** 🎉
