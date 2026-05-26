from flask import Flask, request, jsonify
import sqlite3
import uuid

app = Flask(__name__)

# DB setup
def init_db():
    """Starts SQLIte database and creates table if it doesn't exist"""
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS saved_documents (
            document_id TEXT PRIMARY KEY,
            user_id TEXT NOT NULL,
            document_title TEXT NOT NULL,
            content TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

# Start db
init_db()

# Auth helper
def check_auth(request):
    """Dummy authorization check"""
    auth_header = request.headers.get('Authorization')
    if not auth_header or "Bearer" not in auth_header:
        return False
    return True #Not real auth check currently

# API Endpoints

# Save Documents
@app.route('/api/data/save', methods=['POST'])
def save_document():
    if not check_auth(request):
        return jsonify({"error": "Unauthorized"}), 401

    data = request.get_json()
    
    # Validate required parameters
    if not data or not all(k in data for k in ("user_id", "document_title", "content")):
        return jsonify({"error": "Missing required parameters"}), 400

    # Generate a unique ID
    doc_id = "doc_" + str(uuid.uuid4())[:8]

    try:
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO saved_documents (document_id, user_id, document_title, content)
            VALUES (?, ?, ?, ?)
        ''', (doc_id, data['user_id'], data['document_title'], data['content']))
        conn.commit()
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        conn.close()

    return jsonify({
        "success": True,
        "message": "Document saved successfully.",
        "document_id": doc_id
    }), 201


# Retrieve Saved Documents
@app.route('/api/data/retrieve/<user_id>', methods=['GET'])
def retrieve_documents(user_id):
    try:
        conn = sqlite3.connect('database.db')
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute('SELECT document_id, document_title FROM saved_documents WHERE user_id = ?', (user_id,))
        rows = cursor.fetchall()
        
        documents = [{"document_id": row["document_id"], "document_title": row["document_title"]} for row in rows]
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        conn.close()

    return jsonify({
        "success": True,
        "documents": documents
    }), 200


# Delete Saved Documents
@app.route('/api/data/delete/<document_id>', methods=['DELETE'])
def delete_document(document_id):
    if not check_auth(request):
        return jsonify({"error": "Unauthorized"}), 401

    try:
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()
        cursor.execute('DELETE FROM saved_documents WHERE document_id = ?', (document_id,))
        conn.commit()
        
        if cursor.rowcount == 0:
            return jsonify({"error": "Document not found."}), 404
            
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        conn.close()

    return jsonify({"success": True, "message": "Document deleted successfully."}), 200


if __name__ == '__main__':
    app.run(port=5002, debug=True)