const display = document.getElementById('display')
const resetButton = document.getElementById('reset')
const startButton = document.getElementById('start')
const stopButton = document.getElementById('stop')

let timer
let isRunning = false
let startTime = 0
let elapsedTime = 0


startButton.onclick = () => {
    if (!isRunning) {
        startTime = Date.now() - elapsedTime
        isRunning = true
        timer = setInterval(updateTime, 10)
    }
}

stopButton.onclick = () => {
    if (isRunning) {
        isRunning = false
        clearInterval(timer)
    }
}

resetButton.onclick = () => {
    if (isRunning) {
        clearInterval(timer)
        startTime = 0
        elapsedTime = 0
        isRunning = false
    } else {
        startTime = 0
        elapsedTime = 0
    }
    display.textContent = '00:00:00:00'
}

function updateTime() {
    elapsedTime = Date.now() - startTime
    let hoursD = Math.floor(elapsedTime / (1000 * 60 * 60))
    let minutesD = Math.floor(elapsedTime / (1000 * 60) % 60)
    let secondsD = Math.floor(elapsedTime / 1000 % 60)
    let microSecondsD = Math.floor(elapsedTime % 1000 / 10)

    let hours = hoursD.toString().padStart(2, '0')
    let minutes = minutesD.toString().padStart(2, '0')
    let seconds = secondsD.toString().padStart(2, '0')
    let microSeconds = microSecondsD.toString().padStart(2, '0')

    display.textContent = `${hours}:${minutes}:${seconds}:${microSeconds}`
}