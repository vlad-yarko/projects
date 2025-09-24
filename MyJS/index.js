const counter = document.getElementById('counter')
const reset = document.getElementById('reset')
const increase = document.getElementById('increase')
const decrease = document.getElementById('decrease')


reset.onclick = () => {
    counter.textContent = 0
}


increase.onclick = () => {
    let count = Number(counter.textContent)
    count++
    counter.textContent = count
}

decrease.onclick = () => {
    let count = Number(counter.textContent)
    count--
    counter.textContent = count
}