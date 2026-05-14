from deep_translator import GoogleTranslator

text = input("Enter text: ")
dest = input("Translate to (te=Telugu, hi=Hindi, fr=French): ")

translated = GoogleTranslator(source='auto', target=dest).translate(text)

print("Translated Text:", translated)