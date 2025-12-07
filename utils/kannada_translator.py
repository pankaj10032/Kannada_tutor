"""
Kannada translation utilities
"""

import google.generativeai as genai
import os
from typing import Optional

def translate_to_kannada(text: str) -> str:
    """Translate text to Kannada using Google Gemini"""
    api_key = os.getenv('GOOGLE_API_KEY')
    if not api_key:
        return text
    
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-pro')
        
        prompt = f"Translate the following text to Kannada (ಕನ್ನಡ):\n\n{text}\n\nProvide only the Kannada translation."
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        print(f"Translation error: {e}")
        return text

def ensure_kannada(text: str, fallback: Optional[str] = None) -> str:
    """Ensure text is in Kannada, translate if needed"""
    # Simple check - can be enhanced
    kannada_chars = set('ಅಆಇಈಉಊಋಎಏಐಒಓಔಕಖಗಘಙಚಛಜಝಞಟಠಡಢಣತಥದಧನಪಫಬಭಮಯರಲವಶಷಸಹಳ')
    
    if any(char in kannada_chars for char in text):
        return text
    
    # Translate if not in Kannada
    translated = translate_to_kannada(text)
    return translated if translated else (fallback or text)

