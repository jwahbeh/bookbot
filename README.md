# Bookbot

A command-line tool that analyzes a plain-text book and reports its word
count and how often each letter appears. Built as the guided project in
[boot.dev](https://www.boot.dev)'s backend developer path.

## What it does

Given the path to a text file, Bookbot prints:

- the total word count
- how many times each letter appears, most common first
- letters only: spaces, punctuation, and digits are skipped

Example output:

```
============ BOOKBOT ============
Analyzing book found at books/frankenstein.txt...
----------- Word Count ----------
Found 75767 total words
--------- Character Count -------
e: 44538
t: 29493
a: 25894
...
============= END ===============
```

## Built with

- Python 3, standard library only (no installs needed)

## Run it

Requires Python 3.

```bash
git clone https://github.com/jwahbeh/bookbot.git
cd bookbot
python3 main.py books/frankenstein.txt
```

Pass the path to any `.txt` file. If you forget the path, Bookbot prints a
usage message and exits with an error code:

```
Usage: python3 main.py <path_to_book>
```

The `books/` folder includes *Frankenstein*, *Moby Dick*, and
*Pride and Prejudice* from Project Gutenberg.

## What's in here

- `main.py`: entry point; reads the book, handles command-line arguments, prints the report
- `stats.py`: word count, character counting, and sorting
- `books/`: sample texts

## What I learned

- Splitting a program into small functions that each do one job (counting,
  sorting, printing)
- Sorting a list of tuples by a chosen value with `sorted()` and a `key`
  function
- Filtering with `str.isalpha()`
- Reading command-line arguments with `sys.argv` and exiting cleanly with
  `sys.exit(1)` when the input is missing
