# Author: Ammar Khan
# Date: 2026-12-22
import string

def read_document(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            # Read its contents
            content = file.read()
        # Return the contents
        return content
    except FileNotFoundError as error:
        raise FileNotFoundError(f"Document not found: {file_path}") from error

def lowercase_text(text):
    return text.lower()

def remove_punctuation(text):
    # Accept a string
    # Create an empty list to store the processed characters
    result = []
    # Loop through every character in the string
    for i in range(len(text)):
        char = text[i]
        # If the character is punctuation, append a space
        if char in string.punctuation:
            result.append(" ")
        # Otherwise, append the original character
        else:
            result.append(char)
    # Combine the list into a string
    # Return the result
    return "".join(result)

def tokenize_text(text):
    tokenized = text.split()
    return tokenized

def process_document(file_path):
    # Step 1: Read the document
    content = read_document(file_path)
    # Step 2: Convert the text to lowercase
    content = lowercase_text(content)
    # Step 3: Remove punctuation
    content = remove_punctuation(content)
    # Step 4: Tokenize the text
    tokens = tokenize_text(content)
    # Return the processed words
    return tokens