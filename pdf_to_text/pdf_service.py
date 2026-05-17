from flask import Flask, request, jsonify
import pypdf

app = Flask(__name__)

@app.route('/extract', methods=['POST'])
def extract_text():
    print("--- Incoming Request: PDF Extraction ---")
    if 'file' not in request.files:
        return jsonify({"error": "Missing file in request"}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No file selected"}), 400

    try:
        reader = pypdf.PdfReader(file)
        extracted_content = []
        for page in reader.pages:
            text = page.extract_text()
            if text:
                extracted_content.append(text)
        
        return jsonify({
            "status": "success",
            "filename": file.filename,
            "page_count": len(reader.pages),
            "text": "\n".join(extracted_content)
        }), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(port=5001, debug=True)