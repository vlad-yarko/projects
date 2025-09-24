const clock = document.getElementById('clock')

const mainClock = function() {
    let time
    let currentTime = new Date()
    let currentSeconds = currentTime.getSeconds().toString().padStart(2, '0')
    let currentMinutes = currentTime.getSeconds().toString().padStart(2, '0')
    let currentHours = currentTime.getHours().toString().padStart(2, '0')
    time = `${currentHours}:${currentMinutes}:${currentSeconds}`
    clock.textContent = time
}

setInterval(mainClock, 1000)