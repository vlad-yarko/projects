const buttonCenter = document.getElementById('center')
const buttonUsual = document.getElementById('usual')


buttonCenter.onclick = () => {
    document.getElementById('text').innerHTML = "<h1 class='center' id='text'>YOYO</h1>"
}

buttonUsual.onclick = () => {
    document.getElementById('text').innerHTML = "<h1 id='text'>YOYO</h1>"
}