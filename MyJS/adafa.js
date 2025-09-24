const myObj = {
    name: 'Vlad',
    age: 15,
    pants: ['yo', 'bo', 'co'],
    add_info: {
        a: 1,
        b: 2,
        c: 3
    }
}

const myFunc = function({ name, age, pants }) {
    const first_pant = pants[0]
    return `${name} is ${age} years old and hass ${first_pant}`
}


console.log(myFunc(myObj))