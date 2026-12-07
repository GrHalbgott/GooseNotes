# Goose Notes for Desktop Goose

More Notes. For [Desktop Goose](https://samperson.itch.io/desktop-goose). Using Python and Ollama. Any questions?

## Requirements

- [uv](https://docs.astral.sh/uv/)
- [Ollama](https://ollama.com/download)
- Well, that's it.

## Setup

Use uv to setup the python environment:

```shell
uv sync
```

Next, run a local model with Ollama. As of Dec 2026, I recommend something like [llama3.2:latest](https://ollama.com/library/llama3.2) (2 GB) or [qwen3.5:4b](https://ollama.com/library/qwen3.5) (3.3 GB), but it also runs easily with [qwen2.5:1.5b](https://ollama.com/library/qwen2.5) (1 GB), though results are not too great. Everything else is overkill and not worth it (or is it?).

1. Ensure Ollama is running with `sudo systemctl status ollama`. If not, use `ollama serve` to start it.
2. Pull a model (only on first pull) with `ollama pull <your_model>`
3. Run the pulled model and test if it works with:

```shell
ollama run <your_model> "Say hello"
```

It is now available at `localhost:11434`. Congrats, you now have a local LLM!

> There is more info about Ollama usage and [running local models](https://docs.ollama.com/quickstart#run-a-model-locally) in their docs.

## Usage

```shell
uv run goose-notes.py -n 25 -o NotepadMessages --model llama3.2
```

| Option | Default | Description |
|---|---|---|
| `-n`, `--count` | 10 | Number of notes to generate |
| `-o`, `--out` | `NotepadMessages` | Output folder |
| `--model` | `llama3.2` | Local Ollama model (must be installed, cloud models are rejected) |

## Installing the notes

Copy the generated `.txt` files into this folder inside your Desktop Goose directory:

- `Assets/Text/NotepadMessages/`

Folder layout can differ between versions, so check against your install. Restart the goose afterwards.

## Contribution

Any advice, improvement, or question is welcome on all communication channels!

Note that the repository supports pre commit hooks defined in the `.pre-commit-config.yaml` file.
For the description of each hook visit the documentation of:

- [git pre-commit hooks](https://github.com/pre-commit/pre-commit-hooks)
- [ruff pre-commit hooks](https://github.com/astral-sh/ruff-pre-commit)

Run `uv run pre-commit install` to activate them.

## License

This project is licensed under the MIT License - see the [LICENSE file](./LICENSE) for details.