import re
from flask import Flask, request, jsonify

app = Flask(__name__)

# Standard headers that signify a requirements section, or anything where it shows skills that you should have going into it
REQUIREMENT_HEADERS = [
    "requirements", "basic qualifications", "preferred skills", 
    "responsibilities", "what you will do", "what we look for", "experience"
]

# Standard headers that mean the requirements section is OVER
END_HEADERS = [
    "benefits", "compensation", "pay range", "additional requirements", 
    "itar requirements", "about the company", "equal opportunity", "perks"
]

def extract_requirements_section(text):
    # Split text into lines to process structurally
    lines = text.split('\n')
    captured_lines = []
    inside_requirements = False
    
    for line in lines:
        cleaned_line = line.strip()
        if not cleaned_line:
            continue
            
        # Clean up common line markers to analyze the raw heading text
        match_text = cleaned_line.lower().strip(":-*•›")
        
        # Check if we just entered a requirements section
        if any(heading in match_text for heading in REQUIREMENT_HEADERS):
            inside_requirements = True
            captured_lines.append(f"--- {cleaned_line} ---") # Keep a clean visual marker for the header
            continue
            
        # Check if we hit an exit header that terminates the section
        if inside_requirements and any(end_heading in match_text for end_heading in END_HEADERS):
            inside_requirements = False
            break # Stop processing immediately to drop the rest of the noise
            
        # If we are currently inside a targeted section, collect the text
        if inside_requirements:
            captured_lines.append(cleaned_line)
            
    return "\n".join(captured_lines)

@app.route('/process', methods=['POST'])
def snip_sections():
    data = request.get_json()
    
    if not data or 'text' not in data:
        return jsonify({"error": "Missing 'text' key in request body"}), 400
    
    raw_text = data['text']
    
    # Extract only the target blocks
    requirements_block = extract_requirements_section(raw_text)
    
    return jsonify({
        "has_content": len(requirements_block) > 0,
        "requirements_section_only": requirements_block
    })

if __name__ == '__main__':
    print("Section Snipper (Boundary Detection) running on http://127.0.0.1:5002")
    app.run(port=5002, debug=True)