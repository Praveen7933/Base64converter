import os
import io
from flask import Flask, request, render_template, send_file, flash, redirect, url_for
from werkzeug.utils import secure_filename
import core

app = Flask(__name__)
app.secret_key = 'super_secret_key_base64'

@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')

@app.route('/encode', methods=['POST'])
def encode_file():
    if 'file' not in request.files:
        flash('No file part provided.', 'error')
        return redirect(url_for('index'))
        
    file = request.files['file']
    if file.filename == '':
        flash('No selected file.', 'error')
        return redirect(url_for('index'))
        
    try:
        # Read raw bytes
        file_bytes = file.read()
        encoded_str = core.encode(file_bytes)
        
        # Return the encoded text to the UI
        return render_template('index.html', encoded_result=encoded_str)
    except Exception as e:
        flash(f'Error during encoding: {str(e)}', 'error')
        return redirect(url_for('index'))

@app.route('/decode', methods=['POST'])
def decode_file():
    if 'file' not in request.files:
        flash('No file part provided.', 'error')
        return redirect(url_for('index'))
        
    file = request.files['file']
    if file.filename == '':
        flash('No selected file.', 'error')
        return redirect(url_for('index'))
        
    try:
        # Read base64 string
        b64_str = file.read().decode('utf-8')
        decoded_bytes = core.decode(b64_str)
        
        # Attempt to decode as utf-8 to display
        try:
            decoded_str = decoded_bytes.decode('utf-8')
        except UnicodeDecodeError:
            decoded_str = "Error: This file is binary and cannot be displayed as text."
            
        return render_template('index.html', decoded_result=decoded_str)
    except Exception as e:
        flash(f'Error during decoding: {str(e)}', 'error')
        return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True, port=5000)
