const divisionPositive = (a, b) => {
    if (b === 0) {
        throw new Error('Division ny zero')
    } else if (b <= -1) {
        throw new Error('This is positive divsion')
    } else {
        result = a / b
        return result
    }
}


console.log(divisionPositive(10, 2))
console.log(divisionPositive(10, 0))