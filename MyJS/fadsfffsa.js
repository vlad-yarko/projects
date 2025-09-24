const myString = 'abcdefg'
const myArray = new Array('a', true, false, undefined, new Array(1, 2, 3))

for (const element of myString) {
    console.log(element)
}
console.log('---')
for (const element of myArray) {
    console.log(element)
}
/*\7