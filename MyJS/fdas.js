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

Object.keys(obj).forEach(key => Object.keys(obj[key]).forEach(element => console.log(obj[key][element])))