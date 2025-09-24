const button = document.getElementById("calcButton")

button.addEventListener("click", function() {
    const res = parseFloat(document.getElementById('a').value) * parseFloat(document.getElementById('b').value)
    document.getElementById('result').textContent = res
})