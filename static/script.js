 const audio = document.getElementById("audio");
    const playBtn = document.getElementById("play");
    const pauseBtn = document.getElementById("pause");
    const progressContainer = document.getElementById("progress-container");
    const progress = document.getElementById("progress");
    const currentTimeEl = document.getElementById("current-time");
    const totalTimeEl = document.getElementById("total-time");

    // Play
    playBtn.addEventListener("click", () => {
      audio.play();
      playBtn.style.display = "none";
      pauseBtn.style.display = "flex";
    });

    // Pause
    pauseBtn.addEventListener("click", () => {
      audio.pause();
      playBtn.style.display = "flex";
      pauseBtn.style.display = "none";
    });

    // Update progress
    audio.addEventListener("timeupdate", () => {
      const { currentTime, duration } = audio;
      const progressPercent = (currentTime / duration) * 100;
      progress.style.width = `${progressPercent}%`;

      // format time
      let currMin = Math.floor(currentTime / 60);
      let currSec = Math.floor(currentTime % 60);
      if (currSec < 10) currSec = "0" + currSec;

      let durMin = Math.floor(duration / 60);
      let durSec = Math.floor(duration % 60);
      if (durSec < 10) durSec = "0" + durSec;

      currentTimeEl.textContent = `${currMin}:${currSec}`;
      if (!isNaN(durMin)) {
        totalTimeEl.textContent = `${durMin}:${durSec}`;
      }
    });

    // Seek by clicking progress bar
    progressContainer.addEventListener("click", (e) => {
      const width = progressContainer.clientWidth;
      const clickX = e.offsetX;
      const duration = audio.duration;
      audio.currentTime = (clickX / width) * duration;
    });