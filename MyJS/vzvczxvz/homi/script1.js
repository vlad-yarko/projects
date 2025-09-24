const button1 = document.getElementById('task1Calculate')
const button2 = document.getElementById('task2Calculate')


button1.addEventListener("click", function() {
    const number = document.getElementById('task1').value
    const cube = number ** 3
    const square = number ** 2
    const division = number % 5
    document.getElementById('cube').textContent = `Cube: ${cube}`
    document.getElementById('square').textContent = `Square: ${square}`
    document.getElementById('five').textContent = `Division: ${division}`
})


const iteretion = function(n) {
    if (n % 2 == 0) {
        a = 'even'
    } else {
        a = 'odd'
    }
    document.getElementById('task2_num').textContent = `${n} - ${a}`
}


button2.addEventListener("click", function() {
    for (let i = 1; i < 11; i++) {
        setTimeout(iteretion(i), 2000)
    }
})

button3.addEventListener("click", function() {
    const colors = ["red", "blue", "green", "yellow", "purple"]
    let index = 0
    document.body.style.backgroundColor = colors[index]
    index ++
    if (index == 5) {
        index = 0
    }
})
