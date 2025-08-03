from utils.translator import PaliTranslator

def main():
    translator = PaliTranslator("data/pali_dictionary.json")
    
    print("🔤 Devanagari Pali → English Translator")
    print("Type a sentence (or 'q' to quit)\n")
    
    while True:
        sentence = input("📝 Enter Devanagari Pali sentence: ").strip()
        if sentence.lower() == 'q':
            print("👋 Exiting translator.")
            break
        
        translation = translator.translate_sentence(sentence)
        print("📘 Translation:", translation)
        print()

if __name__ == "__main__":
    main()
