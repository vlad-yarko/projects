const right = document.getElementById("right")
const left = document.getElementById("left")
let slides = document.querySelectorAll(".slides img")
let currentIndex = 0

document.addEventListener("DOMContentLoaded", () => {
    let currentSlide = slides[0]
    currentSlide.classList.remove("hide")
    currentSlide.classList.add("display")
})

right.addEventListener("click", () => {
    currentIndex++
    if (currentIndex === 3) {
        currentIndex = 0
    }
    let currentSlide = slides[currentIndex]
    currentSlide.classList.remove("hide")
    currentSlide.classList.add("display")
    let prevSlide = slides[currentIndex - 1]
    prevSlide.classList.remove("display")
    prevSlide.classList.add("hide")
})

left.addEventListener("click", () => {
    currentIndex--
    let a = true
    if (currentIndex === -1) {
        currentIndex = 2
        a = false
    }
    let currentSlide = slides[currentIndex]
    currentSlide.classList.remove("hide")
    currentSlide.classList.add("display")
    let prevSlide
    if (a) {
        prevSlide = slides[currentIndex + 1]
        prevSlide.classList.remove("display")
        prevSlide.classList.add("hide")
    } else {
        prevSlide = slides[0]
        prevSlide.classList.remove("display")
        prevSlide.classList.add("hide")
    }

})

/*function next() {

}

function previous() {

}*/