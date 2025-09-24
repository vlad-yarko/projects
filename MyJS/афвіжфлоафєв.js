class Person {

    static variable = "YOYO"

    constructor(name, age) {
        this.name = name
        this.age = age
    }

    shout() {
        return `I am ${this.name}`
    }

    static staticMethod() {
        return this.variable
    }
}


const person1 = new Person('Vlad', 15)

console.log(Person.variable)
console.log(Person.staticMethod())

console.dir(Person.prototype === person1.__proto__)