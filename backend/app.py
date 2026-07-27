from flask import Flask, request, jsonify, send_from_directory
from werkzeug.utils import secure_filename
from config import UPLOAD_FOLDER, ALLOWED_EXTENSIONS, MAX_FILE_SIZE
from database import init_db, add_song, get_all_songs, get_song_by_id, delete_song
import os
import uuid

app = Flask(__name__)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE

CORS_HEADERS = {
    'Access-Control-Allow-Origin': '*',
    'Access-Control-Allow-Methods': 'GET, POST, DELETE, OPTIONS',
    'Access-Control-Allow-Headers': 'Content-Type',
}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/api/songs', methods=['GET'])
def get_songs():
    songs = get_all_songs()
    songs_list = []
    for song in songs:
        songs_list.append({
            'id': song['id'],
            'title': song['title'],
            'artist': song['artist'],
            'genre': song['genre'],
            'description': song['description'],
            'filename': song['filename'],
            'format': song['format'],
            'file_size': song['file_size'],
            'duration': song['duration'],
            'upload_date': song['upload_date']
        })
    return jsonify(songs_list), 200, CORS_HEADERS

@app.route('/api/songs/<int:song_id>', methods=['GET'])
def get_song(song_id):
    song = get_song_by_id(song_id)
    if song:
        return jsonify({
            'id': song['id'],
            'title': song['title'],
            'artist': song['artist'],
            'genre': song['genre'],
            'description': song['description'],
            'filename': song['filename'],
            'format': song['format'],
            'file_size': song['file_size'],
            'duration': song['duration'],
            'upload_date': song['upload_date']
        }), 200, CORS_HEADERS
    return jsonify({'error': 'Song not found'}), 404, CORS_HEADERS

@app.route('/api/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({'success': False, 'message': 'No file provided'}), 400, CORS_HEADERS
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'success': False, 'message': 'No file selected'}), 400, CORS_HEADERS
    
    if not allowed_file(file.filename):
        return jsonify({'success': False, 'message': 'Invalid file format. Only MP3 and WAV allowed'}), 400, CORS_HEADERS
    
    title = request.form.get('title', 'Untitled')
    artist = request.form.get('artist', 'Unknown')
    genre = request.form.get('genre', 'Unknown')
    description = request.form.get('description', '')
    
    # Generate secure filename with UUID to prevent overwrites
    original_filename = secure_filename(file.filename)
    file_extension = original_filename.rsplit('.', 1)[1].lower()
    unique_filename = f"{uuid.uuid4().hex}.{file_extension}"
    
    file_path = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
    file.save(file_path)
    
    file_size = os.path.getsize(file_path)
    
    # Add song to database
    song_id = add_song(
        title=title,
        artist=artist,
        genre=genre,
        description=description,
        filename=unique_filename,
        format=file_extension,
        file_size=file_size,
        duration=None  # Duration would require audio analysis library
    )
    
    return jsonify({
        'success': True,
        'message': 'Canción subida correctamente',
        'song': {
            'id': song_id,
            'title': title,
            'artist': artist,
            'format': file_extension
        }
    }), 200, CORS_HEADERS

@app.route('/api/songs/<int:song_id>', methods=['DELETE'])
def delete_song_endpoint(song_id):
    filename = delete_song(song_id)
    if filename:
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        if os.path.exists(file_path):
            os.remove(file_path)
        return jsonify({'success': True, 'message': 'Song deleted successfully'}), 200, CORS_HEADERS
    return jsonify({'success': False, 'message': 'Song not found'}), 404, CORS_HEADERS

@app.route('/uploads/<filename>', methods=['GET'])
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'healthy'}), 200, CORS_HEADERS

@app.before_request
def handle_options():
    if request.method == 'OPTIONS':
        response = jsonify({'status': 'ok'})
        response.headers.update(CORS_HEADERS)
        return response

if __name__ == '__main__':
    # Ensure upload folder exists
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)
    
    # Initialize database
    init_db()
    
    app.run(debug=True, host='0.0.0.0', port=5000)
