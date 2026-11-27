# Log Event Counter

## Description

A simple Python program that reads log events from standard input until EOF and counts three types of events:

- `INFO`: Normal messages.
- `WARN`: Warning messages.
- `ERROR`: Error messages.

Unknown words are ignored.

## How It Works

1. Initialize three counters to zero.
2. Read input using `sys.stdin`.
3. Split each line into words using `split()`.
4. Check each word and increment its counter using `+=`.
5. Print the final counts when EOF is reached.

## Usage

Run the program:

```bash
python3 counter.py
```

Enter your events and press `Ctrl+D` to finish.

You can also read events from a file:

```bash
cat test.txt | python3 counter.py
```

## Testing

```bash
printf 'INFO ERROR INFO\nWARN UNKNOWN\n' | python3 counter.py
```

Expected output:

```text
INFO=2 WARN=1 ERROR=1
```

Empty input test:

```bash
printf '' | python3 counter.py
```

Expected output:

```text
INFO=0 WARN=0 ERROR=0
```

## What I Learned

- Standard input (`sys.stdin`).
- End Of File (EOF).
- String splitting (`split()`).
- Nested loops.
- Counters and increment operators (`+=`).
- Linux pipes (`|`).
- Handling empty input and unknown words.
