const button3 = document.getElementById('task3Calculate')

let index = 0

button3.addEventListener("click", function() {
    const colors = ["red", "blue", "green", "yellow", "purple"]
    document.body.style.backgroundColor = colors[index]
    index ++
    if (index == 5) {
        index = 0
    }
})