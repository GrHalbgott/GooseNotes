#!/usr/bin/env python3
"""Generate Desktop Goose notepad messages with a local Ollama model.

Example:
    uv run goose-notes.py -n 20
    uv run goose-notes.py -n 5 -o NotepadMessages --model llama3.2

Then copy the .txt files into Goose's Assets/Text/NotepadMessages folder.
"""

import argparse
import json
import os
import sys
import urllib.request
import urllib.error


def ask(model, prompt):
	"""Send a prompt to the local Ollama server and return the raw reply text."""
	payload = {
		'model': model,
		'stream': False,
		'options': {'temperature': 1.0},
		'format': {'type': 'array', 'items': {'type': 'string'}},
		'messages': [{'role': 'user', 'content': prompt}],
	}
	req = urllib.request.Request(
		'http://localhost:11434/api/chat',  # TODO: add different hosts/ports (cloud mode?)
		json.dumps(payload).encode(),
		{'content-type': 'application/json'},
	)
	try:
		with urllib.request.urlopen(req, timeout=60) as r:
			return json.load(r)['message']['content']
	except urllib.error.HTTPError as e:
		sys.exit(f'Ollama error {e.code}: {e.read().decode()[:500]}')
	except urllib.error.URLError as e:
		sys.exit(f'Cannot reach Ollama ({e.reason}). Is `ollama serve` running?')


def build_prompt(count):
	"""Build the prompt that asks the model for GooseNotes."""
	parts = [
		f"Write {count} short notes that a mischievous goose leaves on a person's computer screen.",
		'Each note is between 1-25 words long and has a maximum of 120 characters in total.',
		'The tone is funny, in-character, and addressed directly to the user.',
		"Vary the topics: the user's work, procrastination, snacks, honking, stolen cursors, bread, philosophy, empty threats, support, mild insults.",
		'No quotation marks around the notes.',
		'Return ONLY a JSON array of strings.',
		# TODO: add args to customize prompt
	]
	return '\n'.join(parts)


def parse(text):
	"""Parse the model's reply from JSON into a list of note strings."""
	try:
		data = json.loads(text)
	except json.JSONDecodeError:
		return []
	if not isinstance(data, list):
		return []
	return [s.strip() for s in data if isinstance(s, str) and s.strip()]


def main():
	p = argparse.ArgumentParser(
		description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
	)
	p.add_argument('-n', '--count', type=int, default=10, help='number of notes (default: 10)')
	p.add_argument('-o', '--out', default='NotepadMessages', help='output folder')
	p.add_argument('--model', default='llama3.2', help='Ollama model (default: llama3.2)')
	args = p.parse_args()

	os.makedirs(args.out, exist_ok=True)

	prompt = build_prompt(args.count)

	notes = []
	for _ in range(5):  # give up after 5 attempts/requests
		# TODO: derive from duplicates and valids
		for note in parse(ask(args.model, prompt)):
			if note not in notes:
				notes.append(note)
		if len(notes) >= args.count:
			break
	notes = notes[: args.count]

	for i, note in enumerate(notes):
		with open(os.path.join(args.out, f'goose_{i:04d}.txt'), 'w', encoding='utf-8') as f:
			f.write(note)

	print(f'Wrote {len(notes)} files to {args.out}/')


if __name__ == '__main__':
	main()
