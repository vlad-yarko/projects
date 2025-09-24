const cancel = document.getElementById('cancel')
const reset = document.getElementById('reset')
const display = document.getElementById('display')
const calculate = document.getElementById('calculate')


function addToDisplay(element) {
    if (display.textContent === '0' || display.textContent === 'e') {
        display.textContent = element
    } else {
        display.textContent += element
    }
}

reset.onclick = function() {
    display.textContent = '0'
}

cancel.onclick = () => {
    let displayContent = display.textContent
    if (displayContent.length === 1) {
        display.textContent = '0'
    } else {
        display.textContent = displayContent.slice(0, displayContent.length - 1)
    }
}

calculate.addEventListener('click', () => {
    try {
        let result = eval(display.textContent)
        display.textContent = result
    } catch(error) {
        display.textContent = 'e'
    }
})
