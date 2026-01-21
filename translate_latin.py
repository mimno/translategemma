#!/usr/bin/env python3
"""
Translator using TranslateGemma via Ollama API.
"""

import argparse
import requests
import json
import sys

# Common language codes and names
LANGUAGES = {
    "en": "English",
    "es": "Spanish",
    "fr": "French",
    "de": "German",
    "it": "Italian",
    "pt": "Portuguese",
    "nl": "Dutch",
    "ru": "Russian",
    "zh": "Chinese",
    "ja": "Japanese",
    "ko": "Korean",
    "ar": "Arabic",
    "hi": "Hindi",
    "la": "Latin",
    "el": "Greek",
    "he": "Hebrew",
    "pl": "Polish",
    "sv": "Swedish",
    "da": "Danish",
    "fi": "Finnish",
    "no": "Norwegian",
    "cs": "Czech",
    "hu": "Hungarian",
    "ro": "Romanian",
    "tr": "Turkish",
    "uk": "Ukrainian",
    "vi": "Vietnamese",
    "th": "Thai",
    "id": "Indonesian",
    "ms": "Malay",
}


def get_language_name(code: str) -> str:
    """Get language name from code, or return the code if unknown."""
    return LANGUAGES.get(code.lower(), code)


def translate(
    text: str,
    source_lang: str = "la",
    target_lang: str = "en",
    model: str = "translategemma:12b"
) -> str:
    """
    Translate text using TranslateGemma through Ollama.

    Args:
        text: The text to translate
        source_lang: Source language code (default: la)
        target_lang: Target language code (default: en)
        model: The Ollama model name (default: translategemma:12b)

    Returns:
        The translated text
    """
    source_name = get_language_name(source_lang)
    target_name = get_language_name(target_lang)

    # Build the prompt using TranslateGemma's required template format
    # Note: Two blank lines before the text to translate is critical
    prompt = f"""You are a professional {source_name} ({source_lang}) to {target_name} ({target_lang}) translator. Your task is to accurately convey the meaning and nuances of the original text while adhering to grammar, vocabulary, and cultural sensitivities.


{text}"""

    url = "http://localhost:11434/api/chat"
    payload = {
        "model": model,
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "stream": False
    }

    try:
        response = requests.post(url, json=payload)
        response.raise_for_status()
        result = response.json()
        return result["message"]["content"]
    except requests.exceptions.ConnectionError:
        return "Error: Cannot connect to Ollama. Make sure Ollama is running (ollama serve)."
    except requests.exceptions.HTTPError as e:
        return f"Error: HTTP {e.response.status_code} - {e.response.text}"
    except (KeyError, json.JSONDecodeError) as e:
        return f"Error: Failed to parse response - {e}"


def interactive_mode(source_lang: str, target_lang: str, model: str):
    """Run the translator in interactive mode."""
    source_name = get_language_name(source_lang)
    target_name = get_language_name(target_lang)

    print(f"{source_name} to {target_name} Translator (using TranslateGemma)")
    print("Enter text to translate (or 'quit' to exit):")
    print("-" * 50)

    while True:
        try:
            text = input(f"\n{source_name}: ").strip()
            if text.lower() in ("quit", "exit", "q"):
                print("Goodbye!")
                break
            if not text:
                continue

            print("Translating...")
            translation = translate(text, source_lang, target_lang, model)
            print(f"{target_name}: {translation}")
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break


def list_languages():
    """Print supported language codes."""
    print("Supported language codes:")
    print("-" * 30)
    for code, name in sorted(LANGUAGES.items(), key=lambda x: x[1]):
        print(f"  {code}  {name}")
    print("\nNote: TranslateGemma supports 55 languages. Use any valid ISO 639-1 code.")


def main():
    parser = argparse.ArgumentParser(
        description="Translate text between languages using TranslateGemma via Ollama.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s "Cogito ergo sum"                     # Latin to English (default)
  %(prog)s -s es -t en "Hola mundo"              # Spanish to English
  %(prog)s -s en -t fr "Hello world"             # English to French
  %(prog)s -s la -t de -i input.txt -o output.txt
  %(prog)s --languages                           # List language codes
        """
    )
    parser.add_argument(
        "text",
        nargs="*",
        help="Text to translate (if not using -i/--input)"
    )
    parser.add_argument(
        "-s", "--source",
        metavar="LANG",
        default="la",
        help="Source language code (default: la for Latin)"
    )
    parser.add_argument(
        "-t", "--target",
        metavar="LANG",
        default="en",
        help="Target language code (default: en for English)"
    )
    parser.add_argument(
        "-i", "--input",
        metavar="FILE",
        help="Input file containing text to translate"
    )
    parser.add_argument(
        "-o", "--output",
        metavar="FILE",
        help="Output file for the translation"
    )
    parser.add_argument(
        "--interactive",
        action="store_true",
        help="Run in interactive mode"
    )
    parser.add_argument(
        "-m", "--model",
        default="translategemma:12b",
        help="Ollama model to use (default: translategemma:12b)"
    )
    parser.add_argument(
        "--languages",
        action="store_true",
        help="List supported language codes and exit"
    )

    args = parser.parse_args()

    # List languages and exit
    if args.languages:
        list_languages()
        return

    # Determine the mode of operation
    if args.interactive:
        interactive_mode(args.source, args.target, args.model)
        return

    # Get input text
    if args.input:
        try:
            with open(args.input, "r", encoding="utf-8") as f:
                text = f.read().strip()
        except FileNotFoundError:
            print(f"Error: Input file '{args.input}' not found.", file=sys.stderr)
            sys.exit(1)
        except IOError as e:
            print(f"Error reading input file: {e}", file=sys.stderr)
            sys.exit(1)
    elif args.text:
        text = " ".join(args.text)
    else:
        # No input provided, run interactive mode
        interactive_mode(args.source, args.target, args.model)
        return

    # Translate
    translation = translate(text, args.source, args.target, args.model)

    # Output result
    if args.output:
        try:
            with open(args.output, "w", encoding="utf-8") as f:
                f.write(translation)
            print(f"Translation written to '{args.output}'")
        except IOError as e:
            print(f"Error writing output file: {e}", file=sys.stderr)
            sys.exit(1)
    else:
        print(translation)


if __name__ == "__main__":
    main()
