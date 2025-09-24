const box = document.querySelector('#box')
const button = document.querySelector('#button')


button.addEventListener('click', event => {
    if (box.style.visibility === 'hidden') {
        button.textContent = 'Hide'
        box.style.visibility = 'visible'
    } else {
        button.textContent = 'Show'
        box.style.visibility = 'hidden'
    }
})

