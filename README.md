# TranslateGemma CLI

A command-line tool for translating text between languages using [TranslateGemma](https://ollama.com/library/translategemma) via the Ollama API.

## Prerequisites

1. **Ollama** - Install from [ollama.com](https://ollama.com)
2. **TranslateGemma model** - Pull the model:
   ```bash
   ollama pull translategemma:12b
   ```
3. **Python 3.7+** with the `requests` library:
   ```bash
   pip install requests
   ```

## Usage

### Basic translation (Latin to English by default)

```bash
python translate_latin.py "Cogito ergo sum"
```

### Specify source and target languages

```bash
python translate_latin.py -s es -t en "Hola mundo"        # Spanish to English
python translate_latin.py -s en -t fr "Hello world"       # English to French
python translate_latin.py -s de -t ja "Guten Morgen"      # German to Japanese
```

### Read from a file

```bash
python translate_latin.py -i input.txt
python translate_latin.py -s fr -t en -i french_text.txt
```

### Write to a file

```bash
python translate_latin.py -i input.txt -o output.txt
python translate_latin.py -s la -t de -i latin.txt -o german.txt
```

### Interactive mode

```bash
python translate_latin.py --interactive
python translate_latin.py -s en -t es --interactive
```

### List supported languages

```bash
python translate_latin.py --languages
```

## Command Line Options

| Option | Description |
|--------|-------------|
| `text` | Text to translate (positional argument) |
| `-s`, `--source LANG` | Source language code (default: `la` for Latin) |
| `-t`, `--target LANG` | Target language code (default: `en` for English) |
| `-i`, `--input FILE` | Input file containing text to translate |
| `-o`, `--output FILE` | Output file for the translation |
| `--interactive` | Run in interactive mode |
| `-m`, `--model MODEL` | Ollama model to use (default: `translategemma:12b`) |
| `--languages` | List supported language codes |
| `-h`, `--help` | Show help message |

## Language Codes

Common language codes (ISO 639-1):

| Code | Language | Code | Language |
|------|----------|------|----------|
| `en` | English | `ja` | Japanese |
| `es` | Spanish | `ko` | Korean |
| `fr` | French | `ar` | Arabic |
| `de` | German | `hi` | Hindi |
| `it` | Italian | `la` | Latin |
| `pt` | Portuguese | `el` | Greek |
| `ru` | Russian | `he` | Hebrew |
| `zh` | Chinese | `tr` | Turkish |

Run `python translate_latin.py --languages` for a full list. TranslateGemma supports 55 languages.

## Model Variants

| Model | Size | Command |
|-------|------|---------|
| 4B | 3.3 GB | `translategemma:4b` |
| 12B | 8.1 GB | `translategemma:12b` |
| 27B | 17 GB | `translategemma:27b` |

## Examples

```bash
# Latin to English (default)
python translate_latin.py "Veni, vidi, vici"

# Spanish to English
python translate_latin.py -s es -t en "Buenos días, ¿cómo estás?"

# English to German
python translate_latin.py -s en -t de "The quick brown fox jumps over the lazy dog"

# Translate a document from French to English
python translate_latin.py -s fr -t en -i document.txt -o translated.txt
```

## Troubleshooting

**"Cannot connect to Ollama"**
- Make sure Ollama is running: `ollama serve`

**"model not found"**
- Pull the model first: `ollama pull translategemma:12b`
