## Password Generator (Python)

Small, interactive password generator that builds a password from:
- letters (a–z, A–Z)
- numbers (0–9)
- symbols (`! @ # $ & *`)

### How it works (diagram)

```mermaid
flowchart TD
	A[Start] --> B[Ask: number of letters]
	B --> C[Ask: number of numbers]
	C --> D[Ask: number of symbols]
	D --> E[Pick random characters]
	E --> F[Shuffle characters]
	F --> G[Join into final password]
	G --> H[Print password]
```

### Requirements
- Python 3.x

### Run

```bash
python main.py
```

When prompted, enter whole numbers (integers).

### Example

If you enter:
- letters: `6`
- numbers: `3`
- symbols: `2`

You’ll get a 11-character password similar to:

```text
fA2*Q0m&8zB
```

Note: output is randomized each run.
