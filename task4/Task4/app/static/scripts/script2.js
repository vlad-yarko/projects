const button2 = document.getElementById('task2Calculate')

const iteretion = function(n) {
    if (n % 2 == 0) {
        a = 'even'
    } else {
        a = 'odd'
    }
    document.getElementById('task2_num').textContent = `${n} - ${a}`
}


button2.addEventListener("click", function() {
    for (let i = 1; i < 11; i++) {
        setTimeout(() => iteretion(i), i * 2000)
    }
})