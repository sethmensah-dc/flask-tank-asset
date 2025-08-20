from flask import Flask, request, jsonify
import os

app = Flask(__name__)

# Ensure the upload directory exists
UPLOAD_FOLDER = os.path.join(app.root_path, 'static', 'uploads', 'farm_layouts')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/save_pdf', methods=['POST'])
def save_pdf():
    if 'pdf' not in request.files:
        return jsonify({'error': 'No file part'}), 400

    file = request.files['pdf']
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400

    # Save the file with the farm ID as the filename
    farm_id = request.form.get('farm_id', 'default_farm_id')
    filename = f"{farm_id}.pdf"
    file_path = os.path.join(UPLOAD_FOLDER, filename)
    file.save(file_path)

    return jsonify({'message': 'PDF saved successfully!', 'file_path': file_path}), 200