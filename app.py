from flask import Flask, render_template, request, jsonify
from ast_parser import CodeParser
from explainer import ComicExplainer
import os

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    data = request.json
    code = data.get('code', '')
    
    # Debug: Print the code received to console
    print("--- RECEIVED CODE ---")
    print(code)
    print("---------------------")

    if not code.strip():
        return jsonify({"error": "No code provided"}), 400

    try:
        # Normalize line endings to avoid issues
        code = code.replace('\r\n', '\n')

        # 1. Parse Code into AST steps
        parser = CodeParser(code)
        raw_steps = parser.parse()
        
        # 2. Add Comic Explanations
        explainer = ComicExplainer()
        comic_steps = explainer.explain(raw_steps)
        
        return jsonify({"steps": comic_steps})
        
    except SyntaxError as e:
        error_msg = f"Syntax Error on line {e.lineno}: {e.msg}"
        print(f"ERROR: {error_msg}")
        return jsonify({"error": error_msg}), 400
    except Exception as e:
        print(f"Server Error: {str(e)}")
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
