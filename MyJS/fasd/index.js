const box = document.getElementById('box')
let x = 0
let y = 0


document.addEventListener('keydown', event => {
    event.preventDefault()
    switch (event.key) {
        case 'ArrowUp':
            y-=20
            box.textContent = '+y'
            break
        case 'ArrowDown':
            y+=20
            box.textContent = '-y'
            break
        case 'ArrowRight':
            x+=20
            box.textContent = '+x'
            break
        case 'ArrowLeft':
            x-=20
            box.textContent = '-x'
    }
    box.style.backgroundColor = 'tomato'
    box.style.top = String(y) + 'px'
    box.style.left = String(x) + 'px'

})


document.addEventListener('keyup', event => {
    box.style.backgroundColor = 'blueviolet'
    box.textContent = 'O'
})