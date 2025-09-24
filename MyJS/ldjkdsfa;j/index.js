const search = document.getElementById('search')

search.addEventListener('click', () => {
    let data = document.getElementById('pokemon').value
    let show = document.getElementById('show')
    fetch(`https://pokeapi.co/api/v2/pokemon/${data}`)
        .then(response => {
            if (response.ok || response.status === 200) {
                return response.json()
            } else {
                throw new Error("Trouble")
            }
        })
        .then(value => show.src = value.sprites.front_default)
        .catch(error => show.alt = error)
})


