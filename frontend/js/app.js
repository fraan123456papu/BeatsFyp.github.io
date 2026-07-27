// Upload functionality
const uploadForm = document.getElementById('uploadForm');
const uploadBtn = document.getElementById('uploadBtn');
const uploadProgress = document.getElementById('uploadProgress');
const progressFill = document.getElementById('progressFill');
const uploadMessage = document.getElementById('uploadMessage');

if (uploadForm) {
    uploadForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const fileInput = document.getElementById('file');
        const file = fileInput.files[0];
        
        if (!file) {
            showUploadMessage('Por favor selecciona un archivo', 'error');
            return;
        }
        
        // Validate file type
        const validTypes = ['audio/mpeg', 'audio/wav', 'audio/x-wav', 'audio/mp3'];
        const fileExtension = file.name.split('.').pop().toLowerCase();
        
        if (fileExtension !== 'mp3' && fileExtension !== 'wav') {
            showUploadMessage('Solo se permiten archivos MP3 y WAV', 'error');
            return;
        }
        
        // Validate file size (50MB max)
        if (file.size > 50 * 1024 * 1024) {
            showUploadMessage('El archivo excede el tamaño máximo de 50MB', 'error');
            return;
        }
        
        const formData = new FormData();
        formData.append('file', file);
        formData.append('title', document.getElementById('title').value);
        formData.append('artist', document.getElementById('artist').value);
        formData.append('genre', document.getElementById('genre').value);
        formData.append('description', document.getElementById('description').value);
        
        uploadBtn.disabled = true;
        uploadBtn.textContent = 'Subiendo...';
        uploadProgress.classList.remove('hidden');
        uploadMessage.classList.add('hidden');
        
        // Simulate progress
        let progress = 0;
        const progressInterval = setInterval(() => {
            progress += 10;
            if (progress > 90) {
                clearInterval(progressInterval);
            }
            progressFill.style.width = progress + '%';
        }, 200);
        
        try {
            const response = await fetch(`${CONFIG.API_URL}/api/upload`, {
                method: 'POST',
                body: formData
            });
            
            clearInterval(progressInterval);
            progressFill.style.width = '100%';
            
            const data = await response.json();
            
            if (data.success) {
                showUploadMessage(data.message, 'success');
                uploadForm.reset();
            } else {
                showUploadMessage(data.message || 'Error al subir el archivo', 'error');
            }
        } catch (error) {
            clearInterval(progressInterval);
            showUploadMessage('Error de conexión con el servidor', 'error');
            console.error('Upload error:', error);
        } finally {
            uploadBtn.disabled = false;
            uploadBtn.textContent = 'Subir canción';
        }
    });
}

function showUploadMessage(message, type) {
    uploadMessage.textContent = message;
    uploadMessage.className = 'upload-message ' + type;
    uploadMessage.classList.remove('hidden');
}

// Library functionality
const songsContainer = document.getElementById('songsContainer');
const audioPlayer = document.getElementById('audioPlayer');
const audioElement = document.getElementById('audioElement');
const playerTitle = document.getElementById('playerTitle');
const playerArtist = document.getElementById('playerArtist');
const closePlayer = document.getElementById('closePlayer');

if (songsContainer) {
    loadSongs();
}

async function loadSongs() {
    try {
        const response = await fetch(`${CONFIG.API_URL}/api/songs`);
        const songs = await response.json();
        
        if (songs.length === 0) {
            songsContainer.innerHTML = '<p class="no-songs">No hay canciones en la biblioteca</p>';
            return;
        }
        
        songsContainer.innerHTML = songs.map(song => `
            <div class="song-card">
                <h3>${escapeHtml(song.title)}</h3>
                <p class="artist">${escapeHtml(song.artist)}</p>
                <p class="meta">Género: ${escapeHtml(song.genre)}</p>
                <p class="meta">Formato: ${song.format.toUpperCase()}</p>
                <p class="meta">Subido: ${formatDate(song.upload_date)}</p>
                ${song.description ? `<p class="description">${escapeHtml(song.description)}</p>` : ''}
                <div class="actions">
                    <button class="btn btn-primary btn-small" onclick="playSong(${song.id}, '${escapeHtml(song.title)}', '${escapeHtml(song.artist)}', '${song.filename}')">
                        Reproducir
                    </button>
                    <a href="${CONFIG.API_URL}/uploads/${song.filename}" download class="btn btn-secondary btn-small">
                        Descargar
                    </a>
                </div>
            </div>
        `).join('');
    } catch (error) {
        console.error('Error loading songs:', error);
        songsContainer.innerHTML = '<p class="no-songs">Error al cargar las canciones. Asegúrate de que el backend esté ejecutándose.</p>';
    }
}

function playSong(id, title, artist, filename) {
    const audioUrl = `${CONFIG.API_URL}/uploads/${filename}`;
    
    audioElement.src = audioUrl;
    playerTitle.textContent = title;
    playerArtist.textContent = artist;
    
    audioPlayer.classList.remove('hidden');
    audioElement.play();
}

if (closePlayer) {
    closePlayer.addEventListener('click', () => {
        audioElement.pause();
        audioElement.src = '';
        audioPlayer.classList.add('hidden');
    });
}

// Utility functions
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

function formatDate(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString('es-ES', {
        year: 'numeric',
        month: 'short',
        day: 'numeric'
    });
}
