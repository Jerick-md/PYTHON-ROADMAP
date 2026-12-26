# 📗 Text Analyzer

A beginner-friendly command-line text analyzer built with Python. It analyzes a paragraph and displays the total word count, most common word, and longest word.

## ✨ Features

- Display the original paragraph
- Count the total number of words
- Identify the most common word
- Find the longest word
- Display the analysis results in the terminal
- Use case-insensitive word counting

## 🛠️ Technologies

- Python 3
- No external libraries required

## 📋 Sample Output

```text
----- TEXT ANALYZER -------
📗 Paragraph:
Hello my name is jeprey

------Analyzed--------

Words count: 5
Most Common Word: hello
Longest word: jeprey
```


4. View the analysis results in the terminal.

## 🗂️ Project Structure

```text
04-text-analyzer/
├── textAnalyzer.py
└── README.md
```

## 🔧 Functions

| Function | Description |
|---|---|
| `countWords()` | Counts the total number of words in the paragraph. |
| `commonWord()` | Identifies the most frequently occurring word. |
| `longestWord()` | Finds the word with the most characters. |
| `main()` | Displays the paragraph and analysis results. |

## 🗂️ Data Structure

The program uses a dictionary to store words and their frequencies.

```python
word_count = {
    "python": 3,
    "is": 2,
    "fun": 1
}
```

Each key represents a word, while its value represents the number of times it appears.

## 📚 Python Concepts Used

- Functions and return values
- Variables
- Strings
- Lists
- Dictionaries
- `for` loops
- `if` and `else` statements
- String methods: `.lower()` and `.split()`
- Built-in functions: `len()` and `max()`
- Lambda functions and the `key` parameter

## ⚠️ Limitations

- The paragraph is currently defined directly in the source code.
- Punctuation is not removed before counting words.
- When multiple words have the same frequency, the first encountered word is returned.
- Analysis results are not saved to a file.

## 🔮 Future Improvements

- Allow users to enter their own paragraph
- Count total characters
- Count total sentences
- Find the shortest word
- Count vowels and consonants
- Remove punctuation before analyzing words
- Read content from `.txt` and `.docx` files
- Save analysis results to a text file
- Display all words and their frequencies

## 👨‍💻 Developer

**Jerick T. Comedia**