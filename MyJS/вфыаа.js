// const sum = function(...numbers) {
//     console.log(typeof numbers)
//     return numbers.reduce((value, variable) => variable += value, 0)
// }
//
//
// console.log(sum(...[1, 2, 3]))


// const joinArray = function(...elements) {
//     return elements.join('\n')
// }
//
//
// console.log(joinArray(...[1, 2, 3, 'a', 'b', ['jo', "jo"], {'name': 'vlad'}]))


// const kwargs1 = function({ name, age }) {
//     return name + age
// }
//
//
// console.log(kwargs1({name: 'Vlad', age: 15}))

//
// const kwargs2 = function({ name, age }) {
//     return name + age
// }
//
//
// const obj = {name: 'Vlad', age: 15}
// console.log({...obj})
// // console.log(kwargs2(...obj))


const kwargs1 = function({ name, age }) {
    return name + age
}


console.log(kwargs1({name: 'Vlad', age: 15}))