#!/usr/bin/env python3
"""
Latin to English translator using TranslateGemma via Ollama API.
"""

import argparse
import requests
import json
import sys


def translate_latin_to_english(text: str, model: str = "translategemma:12b") -> str:
    """
    Translate Latin text to English using TranslateGemma through Ollama.

    Args:
        text: The Latin text to translate
        model: The Ollama model name (default: translategemma:12b)

    Returns:
        The English translation
    """
    # Build the prompt using TranslateGemma's required template format
    # Note: Two blank lines before the text to translate is critical
    prompt = """You are a professional Latin (la) to English (en) translator. Your task is to accurately convey the meaning and nuances of the original text while adhering to grammar, vocabulary, and cultural sensitivities.


""" + text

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


def interactive_mode(model: str):
    """Run the translator in interactive mode."""
    print("Latin to English Translator (using TranslateGemma)")
    print("Enter Latin text to translate (or 'quit' to exit):")
    print("-" * 50)

    while True:
        try:
            latin_text = input("\nLatin: ").strip()
            if latin_text.lower() in ("quit", "exit", "q"):
                print("Goodbye!")
                break
            if not latin_text:
                continue

            print("Translating...")
            translation = translate_latin_to_english(latin_text, model)
            print(f"English: {translation}")
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break


def main():
    parser = argparse.ArgumentParser(
        description="Translate Latin text to English using TranslateGemma via Ollama.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s "Cogito ergo sum"
  %(prog)s -i input.txt -o output.txt
  %(prog)s -i input.txt
  %(prog)s --interactive
        """
    )
    parser.add_argument(
        "text",
        nargs="*",
        help="Latin text to translate (if not using -i/--input)"
    )
    parser.add_argument(
        "-i", "--input",
        metavar="FILE",
        help="Input file containing Latin text"
    )
    parser.add_argument(
        "-o", "--output",
        metavar="FILE",
        help="Output file for the English translation"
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

    args = parser.parse_args()

    # Determine the mode of operation
    if args.interactive:
        interactive_mode(args.model)
        return

    # Get input text
    if args.input:
        try:
            with open(args.input, "r", encoding="utf-8") as f:
                latin_text = f.read().strip()
        except FileNotFoundError:
            print(f"Error: Input file '{args.input}' not found.", file=sys.stderr)
            sys.exit(1)
        except IOError as e:
            print(f"Error reading input file: {e}", file=sys.stderr)
            sys.exit(1)
    elif args.text:
        latin_text = " ".join(args.text)
    else:
        # No input provided, run interactive mode
        interactive_mode(args.model)
        return

    # Translate
    translation = translate_latin_to_english(latin_text, args.model)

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
