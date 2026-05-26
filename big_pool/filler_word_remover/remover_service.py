from flask import Flask, request, jsonify

app = Flask(__name__)

# A standard set of common filler words (stop-words) to remove
# Expanded to aggressively strip verbs, pronouns, and structural noise for job descriptions
# we want to blacklist so we only get numbers, and action words so you know exactly what you want from a job description
FILLER_WORDS = {
    # Original structural fillers
    "the", "a", "an", "and", "but", "or", "if", "then", "because", 
    "as", "until", "while", "of", "at", "by", "for", "with", "about", 
    "against", "between", "into", "through", "during", "before", 
    "after", "above", "below", "to", "from", "up", "down", "in", 
    "out", "on", "off", "over", "under", "again", "further", 
    "once", "here", "there", "when", "where", "why", "how", "all", 
    "any", "both", "each", "few", "more", "most", "other", "some", 
    "such", "no", "nor", "not", "only", "own", "same", "so", "than", 
    "too", "very", "s", "t", "can", "will", "just", "don", "should", "now", # s and t are for don't and what's 
    
    # Pronouns (Noise in job descriptions)
    "i", "me", "my", "myself", "we", "our", "ours", "ourselves", "you", 
    "your", "yours", "yourself", "yourselves", "he", "him", "his", "himself", 
    "she", "her", "hers", "herself", "it", "its", "itself", "they", "them", 
    "their", "theirs", "themselves", "what", "which", "who", "whom", "this", 
    "that", "these", "those", "am", "is", "are", "was", "were", "be", "been", "being",
    
    # Common helper/requirement verbs that dilute core skills
    "have", "has", "had", "having", "do", "does", "did", "doing", "would", 
    "could", "should", "shall", "can", "may", "might", "must", "want", 
    "wants", "need", "needs", "require", "requires", "required", "using", "use"
}

@app.route('/process', methods=['POST'])
def remove_filler_words():
    # Get the JSON data sent from the main program
    data = request.get_json()
    
    if not data or 'text' not in data:
        return jsonify({"error": "Missing 'text' key in request body"}), 400
    
    raw_text = data['text']
    
    # Split text into words, keeping lowercase for matching
    words = raw_text.split()
    
    # Filter out the filler words (ignores punctuation for basic cleanup)
    cleaned_words = [word for word in words if word.lower().strip(".,!?\"'") not in FILLER_WORDS]
    
    # Join the remaining words back into a clean string
    clean_text = " ".join(cleaned_words)
    
    return jsonify({
        "original_text": raw_text,
        "clean_text": clean_text
    })

if __name__ == '__main__':
    # Running this specific service on Port 5001
    print("Filler Word Remover Microservice is running on http://127.0.0.1:5001")
    app.run(port=5001, debug=True)