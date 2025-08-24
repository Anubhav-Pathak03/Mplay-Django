// Get all the necessary DOM elements
const audio = document.getElementById("audio");
const playBtn = document.getElementById("play");
const pauseBtn = document.getElementById("pause");
const progressContainer = document.getElementById("progress-container");
const progress = document.getElementById("progress");
const currentTimeEl = document.getElementById("current-time");
const totalTimeEl = document.getElementById("total-time");

// Play the song and show the pause button
playBtn.addEventListener("click", () => {
 audio.play();
 playBtn.style.display = "none";
 pauseBtn.style.display = "flex";
});

// Pause the song and show the play button
pauseBtn.addEventListener("click", () => {
 audio.pause();
 playBtn.style.display = "flex";
 pauseBtn.style.display = "none";
});

// Function to format time in MM:SS
function formatTime(seconds) {
 const minutes = Math.floor(seconds / 60);
 const secs = Math.floor(seconds % 60);
 return `${minutes}:${secs < 10 ? '0' : ''}${secs}`;
}

// Update progress bar and time display
audio.addEventListener("timeupdate", () => {
 const { currentTime, duration } = audio;
 
 // Update the progress bar
 const progressPercent = (currentTime / duration) * 100;
 progress.style.width = `${progressPercent}%`;

// Update the time display
 currentTimeEl.textContent = formatTime(currentTime);
 if (!isNaN(duration)) {
   totalTimeEl.textContent = formatTime(duration);
 }
});

// Allow seeking by clicking the progress bar
progressContainer.addEventListener("click", (e) => {
 const width = progressContainer.clientWidth;
 const clickX = e.offsetX;
 const duration = audio.duration;
 audio.currentTime = (clickX / width) * duration;
});

// The prev and next buttons require additional logic, which is not included here.
// You would need to handle fetching the next/previous song data from your backend.
// Example:
// nextBtn.addEventListener("click", () => {
//   // Logic to get the next song URL and load it
// });
// prevBtn.addEventListener("click", () => {
//   // Logic to get the previous song URL and load it
// });