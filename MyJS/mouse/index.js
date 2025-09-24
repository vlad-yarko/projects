const area = document.getElementById('box')
let mousePosition = false


area.addEventListener('click', event => {
    console.log(event)
    console.log(event.target)
    event.target.style.backgroundColor = 'tomato'
    event.target.textContent = 'You clicked'
    setTimeout(() => {
        if (mousePosition) {
            area.textContent = 'Do not do that'
            area.style.backgroundColor = 'yellow'
            mousePosition = true
        } else {
            area.textContent = 'Click'
            area.style.backgroundColor = 'green'
            mousePosition = false
        }
    }, 500)
})

area.addEventListener('mouseover', () => {
    mousePosition = true
    area.textContent = 'Do not do that'
    area.style.backgroundColor = 'yellow'
})

area.addEventListener('mouseout', () => {
    mousePosition = false
    area.textContent = 'Click'
    area.style.backgroundColor = 'green'
})