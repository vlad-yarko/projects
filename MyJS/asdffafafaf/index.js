let body = {
    'name': "vlad",
    'age': 15
}

fetch(
    "https://jsonplaceholder.typicode.com/posts",
    {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(body)
    }
)
.then(response => {
    let status = response.status
    console.log(status)
    if (status === 201) {
        return response.json()
    } else {
        throw new Error("LoH")
    }
})
.then(value => console.log(value))
.catch(error => console.error(error))