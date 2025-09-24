function Person(name, age) {
    this.name = name;
    this.age = age
}


const person1 = new Person('Vlad', 15)
console.log(person1.name)


Person.prototype.shout = function() {
    return `I am ${this.name}`
}


const person2 = new Person('bubu', 127)

console.log(person2 instanceof Person)
console.log(person2.shout())

console.log(person1.shout())