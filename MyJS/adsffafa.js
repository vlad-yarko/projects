const arr = [2, 1, 3, 5, 4, 3, 1, 'b', 'd', 'a']
console.log(arr.sort((a, b) => {
    if (typeof a === 'string' && typeof b === 'string') {
        return a.localeCompare(b)
    } else if (typeof a === 'number' && typeof b === 'number') {
        return a - b
    } else {
        return a
    }
}))