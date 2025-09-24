//
//
// function myPromise(number) {
//     return new Promise((resolve, reject) => {
//         if (number <= 0) {
//             return Promise.reject("Number must be positive")
//         } else {
//             resolve(number ** 2)
//         }
//     }).then(result => {
//         return new Promise((resolve, reject) => {
//             console.log('----', 1)
//             console.log(result)
//             let num = result ** 0.5
//             resolve(num ** 3)
//         })
//     }).then(result => {
//         return new Promise((resolve, reject) => {
//             console.log('----', 2)
//             console.log(result)
//             let value = result ** 0.5
//             value = value ** 0.5
//             if (value <= 10) {
//                 reject("HUI")
//             } else {
//                 resolve(value)
//             }
//         })
//     }).then(result => {
//         console.log('----', 3)
//         console.log(result)
//     }).catch(error => {
//         console.error(error)
//     }).finally(() => {
//         console.log("Game over")
//     })
// }
//
//
// myPromise(1)





async function myPromise(number) {
    try {
        let result = await new Promise((resolve, reject) => {
            if (number <= 0) {
                return reject("Number must be positive")
            } else {
                resolve(number ** 2)
            }})
        console.log('----', 1)
        console.log(result)
        result = await new Promise((resolve, reject) => {
                let num = result ** 0.5
                resolve(num ** 3)
            })
        console.log('----', 2)
        console.log(result)
        result = await new Promise((resolve, reject) => {
                let value = result ** 0.5
                value = value ** 0.5
                if (value <= 10) {
                    reject("HUI")
                } else {
                    resolve(value)
                }})
        console.log('----', 3)
        console.log(result)
    } catch (error) {
       console.error(error)
    } finally {
          console.log("Game over")
    }
}


myPromise(1)
