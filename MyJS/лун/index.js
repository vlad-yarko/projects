const box = document.getElementById('box')


document.addEventListener('keydown', (event) => {
    console.log(event.key)
    box.style.color = 'red'
})


document.addEventListener('keyup', (event) => {
    console.log(event.key)
    box.style.color = 'lightblue'
})