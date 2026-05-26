import re
from flask import Flask, request, jsonify

app = Flask(__name__)

def clean_layout_gaps(text):
    # Rule 1: Fix broken single-letter headings (e.g., "F rameworks" -> "Frameworks")
    # Catches a standalone capital letter followed by a space and lowercase letters
    word_split_pattern = re.compile(r'\b([A-Z])\s+([a-z]\w+)\b')
    healed_text = word_split_pattern.sub(lambda m: m.group(1) + m.group(2), text)
    
    # Rule 2: Fix ANY capital letters separated by a space (e.g., "GP A" -> "GPA", "A WS" -> "AWS", "G P A" -> "GPA")
    # Lookahead assertion ensures we match a capital letter, a space, and another capital letter
    acronym_split_pattern = re.compile(r'\b([A-Z]+)\s+([A-Z]+\b)')
    
    # Run a loop to completely catch nested multi-space gaps like G P A
    old_text = ""
    while old_text != healed_text:
        old_text = healed_text
        healed_text = acronym_split_pattern.sub(lambda m: m.group(1) + m.group(2), healed_text)
    
    return healed_text

@app.route('/process', methods=['POST'])
def correct_spelling():
    data = request.get_json()
    if not data or 'text' not in data:
        return jsonify({"error": "Missing 'text' key in request body"}), 400
        
    raw_text = data['text']
    corrected_output = clean_layout_gaps(raw_text)
            
    return jsonify({
        "original_text": raw_text,
        "corrected_text": corrected_output
    })

if __name__ == '__main__':
    print("Pure Structural PDF Layout Healer running on http://127.0.0.1:5003")
    app.run(port=5003, debug=True)











# import re
# from flask import Flask, request, jsonify
# from spellchecker import SpellChecker
# import nltk

# app = Flask(__name__)

# # 1. Initialize the contextual spell checker
# spell = SpellChecker()

# # 2. Load the Universal NLTK Words Database into a high-speed O(1) set
# try:
#     from nltk.corpus import words
#     UNIVERSAL_DICTIONARY = set(word.lower() for word in words.words())
# except LookupError:
#     # Fail-safe in case the download step was skipped
#     nltk.download('words')
#     from nltk.corpus import words
#     UNIVERSAL_DICTIONARY = set(word.lower() for word in words.words())

# def universal_cascade_healer(text):
#     # Step 1: Structural Scan for single-letter layouts ("F rameworks", "D atabases")
#     split_pattern = re.compile(r'\b([A-Z])\s+([a-z]\w+)\b')
    
#     def evaluate_and_glue(match):
#         glued_word = match.group(1) + match.group(2)
#         # Check against both the checker dictionary and our universal dictionary
#         if glued_word.lower() in spell or glued_word.lower() in UNIVERSAL_DICTIONARY:
#             return glued_word
#         corrected = spell.correction(glued_word)
#         return corrected if corrected else glued_word

#     healed_text = split_pattern.sub(evaluate_and_glue, text)
    
#     # Step 2: Clear standalone spacing errors for abbreviations
#     healed_text = re.sub(r'\bGP\s+A\b', 'GPA', healed_text, flags=re.IGNORECASE)
#     healed_text = re.sub(r'\bA\s+WS\b', 'AWS', healed_text, flags=re.IGNORECASE)
    
#     # Step 3: Global word evaluation pass
#     words_list = healed_text.split()
#     final_words = []
    
#     for word in words_list:
#         clean_word = word.strip(".,!?\"'()")
#         punctuation = word.replace(clean_word, "")
        
#         # RULE 1: If it is entirely capitalized (SQL, AWS, GPA, UI, CPU), it is an acronym. Leave it alone!
#         if clean_word.isupper():
#             final_words.append(word)
#             continue
            
#         # RULE 2: If it's a normal word, check if it exists in the universal dictionary dataset
#         word_lower = clean_word.lower()
#         if word_lower in UNIVERSAL_DICTIONARY:
#             final_words.append(word) # Valid universal term, don't change it
#             continue
            
#         # RULE 3: Fallback to contextual spelling correction if it fails both validations
#         # RULE 3: Fallback to contextual spelling correction if it fails both validations
#         if word_lower in spell.unknown([word_lower]):
#             corrected_word = spell.correction(clean_word)
            
#             # CRITICAL FIX: If correction returns None or matches itself, force a candidate search!
#             if not corrected_word or corrected_word == clean_word:
#                 candidates = spell.candidates(clean_word)
#                 if candidates:
#                     # Pick the best choice from the list of alternatives
#                     corrected_word = list(candidates)[0]
            
#             if corrected_word:
#                 if clean_word[0].isupper():
#                     corrected_word = corrected_word.capitalize()
#                 final_words.append(corrected_word + punctuation)
#                 continue
                
#         final_words.append(word)
        
#     return " ".join(final_words)

# @app.route('/process', methods=['POST'])
# def correct_spelling():
#     data = request.get_json()
#     if not data or 'text' not in data:
#         return jsonify({"error": "Missing 'text' key in request body"}), 400
        
#     raw_text = data['text']
#     corrected_output = universal_cascade_healer(raw_text)
            
#     return jsonify({
#         "original_text": raw_text,
#         "corrected_text": corrected_output
#     })

# if __name__ == '__main__':
#     print("Universal Domain Spell Corrector running on http://127.0.0.1:5003")
#     app.run(port=5003, debug=True)