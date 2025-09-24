const chat = document.getElementById('chat')

const ws = new WebSocket('ws://localhost:8000/ws')


ws.onopen = () => {
    let element = document.createElement('li')
    element.textContent = '\nHello friend'
    chat.appendChild(element)
}


ws.onmessage = event => {
    let data = event.data
    let element = document.createElement('li')
    element.textContent = data
    chat.appendChild(element)
}

ws.onclose = () => {
    let element = document.createElement('li')
    element.textContent = "By"
    chat.appendChild(element)
}


function sendMessage() {
    let data = document.getElementById('data')
    ws.send(data.value)
    data.value = ""
}