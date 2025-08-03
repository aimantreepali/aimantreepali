import json
import os

class PaliTranslator:
    def __init__(self, dict_path):
        if not os.path.exists(dict_path):
            raise FileNotFoundError(f"Dictionary file not found at {dict_path}")
        
        with open(dict_path, 'r', encoding='utf-8') as f:
            self.dictionary = json.load(f)

    def translate_word(self, word):
        return self.dictionary.get(word, f"[{word}]")  # fallback for unknown words

    def translate_sentence(self, sentence):
        words = sentence.strip().split()
        translated = [self.translate_word(w) for w in words]
        return ' '.join(translated)
