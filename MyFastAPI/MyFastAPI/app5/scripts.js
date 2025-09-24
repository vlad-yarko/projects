


fetch('postgres.txt')
    .then(response => response.text())
    .then(data => {
        const lines = data.split(/\r?\n/);
        const songsContainer = document.getElementById('allSongs');

        lines.forEach(songName => {
            const songElement = document.createElement('p');
            songElement.textContent = songName;
            songsContainer.appendChild(songElement);
        });

        const button = document.getElementById("play_random");
        const result = document.getElementById("result");

        button.addEventListener('click', function() {
            result.textContent = lines[Math.floor(Math.random() * lines.length)];
        });
    })
