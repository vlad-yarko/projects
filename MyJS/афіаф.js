const person = {
    name: "Vlad",
    age: 15
}


const doCopyObj = function(obj) {
    const copyObj = JSON.parse(JSON.stringify(obj))
    return copyObj
}


const increaseAgeOne = function(obj_copy) {
    obj_copy.age += 1
    return obj_copy
}


copyPerson = increaseAgeOne(doCopyObj(person))

console.log(person)
console.log(copyPerson)