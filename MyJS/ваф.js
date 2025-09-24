const obj = {
    person1: {
        name: 'Vlad',
        age: 15
    },
    person2: {
        name: 'puk',
        age: 0
    }
}

for (const key in obj) {
    for (const person in obj[key]) {
        console.log(`${person}: ${obj[key][person]}`)
    }
}