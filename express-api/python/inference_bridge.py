#!/usr/bin/env python3
"""
Python Bridge for Express.js Text Summarization API
This script is called by Node.js to perform inference using the trained model.
"""

import sys
import json
import os
import pickle
import warnings

# Suppress all warnings to ensure clean JSON output
warnings.filterwarnings('ignore')
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'

# Redirect stderr to devnull to suppress TensorFlow warnings
import io
old_stderr = sys.stderr
sys.stderr = io.StringIO()

# Add project root to path and change working directory
project_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, project_root)

# Change working directory to project root (for relative paths in constants.py)
os.chdir(project_root)

try:
    from dotenv import load_dotenv
    load_dotenv(os.path.join(project_root, '.env'))
except:
    pass


def test_connection():
    """Test that Python is working correctly."""
    print(json.dumps({"status": "ok", "message": "Python bridge is working"}))
    return True


def load_tokenizers():
    """Load the text and summary tokenizers."""
    from utils.constants import MODEL_DIR
    
    text_tokenizer_path = os.path.join(MODEL_DIR, "text_tokenizer.pkl")
    summary_tokenizer_path = os.path.join(MODEL_DIR, "summary_tokenizer.pkl")
    
    with open(text_tokenizer_path, "rb") as f:
        text_tokenizer = pickle.load(f)
    
    with open(summary_tokenizer_path, "rb") as f:
        summary_tokenizer = pickle.load(f)
    
    return text_tokenizer, summary_tokenizer


def do_summarize(text, beam_width=4):
    """Perform text summarization."""
    try:
        from data.preprocessing import clean_text
        from inference.summarize import summarize
        
        # Load tokenizers
        text_tokenizer, summary_tokenizer = load_tokenizers()
        
        # Clean and preprocess text
        cleaned_text = clean_text(text)
        
        # Encode text using tokenizer
        encoded_text = text_tokenizer.encode([cleaned_text])
        
        # Generate summary
        summary = summarize(encoded_text, summary_tokenizer, beam_width=beam_width)
        
        return {"summary": summary, "error": None}
        
    except Exception as e:
        return {"summary": None, "error": str(e)}


def main():
    """Main entry point for the bridge."""
    try:
        # Restore stderr for the final output
        sys.stderr = old_stderr
        
        # Check for test mode
        if len(sys.argv) > 1 and sys.argv[1] == '--test':
            test_connection()
            return
        
        # Get arguments
        if len(sys.argv) < 2:
            print(json.dumps({"error": "No text provided"}))
            return
        
        text = sys.argv[1]
        beam_width = int(sys.argv[2]) if len(sys.argv) > 2 else 4
        
        # Suppress stderr again during inference
        sys.stderr = io.StringIO()
        
        # Perform summarization
        result = do_summarize(text, beam_width)
        
        # Restore stderr for output
        sys.stderr = old_stderr
        
        # Output JSON result (this must be the only stdout output)
        print(json.dumps(result))
        
    except Exception as e:
        sys.stderr = old_stderr
        print(json.dumps({"error": str(e)}))
        sys.exit(1)


if __name__ == "__main__":
    main()

