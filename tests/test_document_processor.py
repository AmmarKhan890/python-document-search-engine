# Author: Ammar Khan
# Date: 2026-12-22
import unittest 
from search_engine.document_processor import read_document, lowercase_text, remove_punctuation, tokenize_text, process_document

class TestDocumentProcessor(unittest.TestCase):
    def test_read_document(self):
        content = read_document("sample_documents/python.txt")
        self.assertIn("Python", content)

    def test_lowercase_text(self):
        text = "PYTHON Is AMAZING"
        content = lowercase_text(text)
        self.assertEqual(content, "python is amazing")

    def test_remove_punctuation(self):
        text = "i, love, love, you!! so, much."
        content = remove_punctuation(text)
        self.assertEqual(content, "i  love  love  you   so  much ")

    def test_tokenize_text(self):
        text = "python    is    so cool  yay"
        token = tokenize_text(text)
        self.assertEqual(token, ["python", "is", "so", "cool", "yay"])

    def test_empty_document(self):
        token = process_document("sample_documents/empty.txt")
        self.assertEqual(token, [])

    def test_missing_document(self):
        with self.assertRaises(FileNotFoundError):
            read_document("sample_documents/missing.txt")

    def test_process_document(self):
        token = process_document("sample_documents/python.txt")
        expected = [
                        "python", "is", "a", "programming", "language",
                        "python", "supports", "several", "data", "structures",
                        "python", "is", "commonly", "used", "for", "data",
                        "processing"
                    ]
        self.assertEqual(token, expected)