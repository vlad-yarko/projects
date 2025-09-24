

function myPromise(number) {
    return new Promise((resolve, reject) => {
        if (number <= 0) {
            return Promise.reject("Number must be positive")
        } else {
            resolve(number ** 2)
        }
    }).then(result => {
        console.log('----', 1)
        console.log(result)
        let num = result ** 0.5
        return num ** 3
    }).then(result => {
        console.log('----', 2)
        console.log(result)
        return Promise.resolve(result)
    }).then(result => {
        console.log('----', 3)
        console.log(result)
        let value = result ** 0.5
        value = value ** 0.5
        if (value <= 10) {
            return Promise.reject("HUI")
        } else {
            return value
        }
    }).then(result => {
        console.log('----', 4)
        console.log(result)
    }).catch(error => {
        console.error(error)
    }).finally(() => {
        console.log("Game over")
    })
}


myPromise(1)