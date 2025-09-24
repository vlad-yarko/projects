const o = {
    name: 'Vlad',
    age: 12
}


console.log(o.hasOwnProperty('age'))

class Person {
    constructor(name, age) {
        this.name = name
        this.age = age
    }

    shout() {
        return `I am ${this.name}`
    }
}


const person1 = new Person('Vlad', 15)
console.log(Person.hasOwnProperty('age'))
console.log(person1.age)
