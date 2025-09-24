const channels = document.querySelectorAll('div .inactive')

document.addEventListener('DOMContentLoaded', () => {
    for (let channel of channels) {
        channel.addEventListener('mouseover', event => {
            event.target.classList.add("active")
            event.target.classList.remove("inactive")
        })
        channel.addEventListener('mouseout', event => {
            event.target.classList.add("inactive")
            event.target.classList.remove("active")
        })
    }
})

