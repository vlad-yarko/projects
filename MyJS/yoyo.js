const myObject = {
    a: 1,
    b: 2,
    c: 3
}

console.log(myObject)

myObject['a'] = 99
myObject['c'] = 4

console.log(myObject.a)
console.log(myObject['c'])

delete myObject.c

console.log(myObject)

newNumber= 'd'

myObject[newNumber] = 5

console.log(myObject)

myObject = {
    b: 1
}