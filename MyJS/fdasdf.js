const person = {
    name: "Vlad",
    age: 15
}


function increaseAge(person) {
    person.age += 1
    return person
}


const person2 = increaseAge(person)

console.log(person.age)


person2.age -= 1

console.log(person2.age)
console.log(person.age)