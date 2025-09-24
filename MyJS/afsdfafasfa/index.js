const buttonsCollection = document.getElementsByTagName('button')

const b = document.createElement('button')
b.textContent = 'Button5'
b.setAttribute('class', 'inactive')
const js = document.body.lastElementChild
document.body.insertBefore(b, js)


for (let button of buttonsCollection) {
    button.addEventListener('click', event => {
        event.target.remove()
    })
    button.addEventListener('mouseover', event => {
        event.target.classList.replace('inactive', 'active')
    })
    button.addEventListener('mouseout', event => {
        event.target.classList.replace('active', 'inactive')
    })
}

