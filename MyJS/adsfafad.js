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

Object.keys(obj).forEach(key => Object.values(obj[key]).forEach(value => console.log(value)))