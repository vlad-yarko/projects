const myArray = new Array(1, 2, 3, 4, 5)

myArray.unshift('a', 'b', 'c')

firstRemove = myArray.shift()

const newMyArray = myArray.map(element => {
    changedElement = element * 3
    return changedElement
})

my