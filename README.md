# Latin to English Translator

A command-line tool that translates Latin text to English using [TranslateGemma](https://ollama.com/library/translategemma) via the Ollama API.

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

### Translate text directly

```bash
python translate_latin.py "Cogito ergo sum"
```

### Read from a file

```bash
python translate_latin.py -i input.txt
```

### Read from a file and write to a file

```bash
python translate_latin.py -i input.txt -o output.txt
```

### Interactive mode

```bash
python translate_latin.py --interactive
```

Or simply run without arguments:

```bash
python translate_latin.py
```

### Use a different model variant

```bash
python translate_latin.py -m translategemma:4b "Veni, vidi, vici"
```

## Command Line Options

| Option | Description |
|--------|-------------|
| `text` | Latin text to translate (positional argument) |
| `-i`, `--input FILE` | Input file containing Latin text |
| `-o`, `--output FILE` | Output file for the English translation |
| `--interactive` | Run in interactive mode |
| `-m`, `--model MODEL` | Ollama model to use (default: `translategemma:12b`) |
| `-h`, `--help` | Show help message |

## Model Variants

TranslateGemma is available in three sizes:

| Model | Size | Command |
|-------|------|---------|
| 4B | 3.3 GB | `translategemma:4b` |
| 12B | 8.1 GB | `translategemma:12b` |
| 27B | 17 GB | `translategemma:27b` |

## Examples

```bash
# Famous quotes
python translate_latin.py "Cogito ergo sum"
# Output: I think, therefore I am.

python translate_latin.py "Veni, vidi, vici"
# Output: I came, I saw, I conquered.

# Translate a document
python translate_latin.py -i cicero.txt -o cicero_english.txt
```

## Troubleshooting

**"Cannot connect to Ollama"**
- Make sure Ollama is running: `ollama serve`

**"model not found"**
- Pull the model first: `ollama pull translategemma:12b`
