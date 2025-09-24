const person = {
    name: 'Vlad',
    age: 15,
    address: 'Mountain'
}

const json_person = JSON.stringify(person)

console.log(json_person)

usual_person = JSON.parse(json_person)

console.log(usual_person)