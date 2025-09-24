const button1 = document.getElementById('task1Calculate')

button1.addEventListener("click", function() {
    const number = document.getElementById('task1').value
    const cube = number ** 3
    const square = number ** 2
    const division = number % 5
    document.getElementById('cube').textContent = `Cube: ${cube}`
    document.getElementById('square').textContent = `Square: ${square}`
    document.getElementById('five').textContent = `Division: ${division}`
})


