// // const person = {
// //     name: "Vlad",
// //     age: 15
// // }


// // const person2 = Object.assign({}, person)

// // person2.age = 16

// // console.log(person.age)
// // console.log(person2['age'])

// const person = {
//     name: "Vlad",
//     age: 15
// }


// const person2 = { ...person }

// person2.age = 16

// console.log(person.age)
// console.log(person2['age']) 


const person = {
    name: "Vlad",
    age: 15
}


const person2 = JSON.parse(JSON.stringify(person))

person2.age = 16

console.log(person.age)
console.log(person2['age']) 