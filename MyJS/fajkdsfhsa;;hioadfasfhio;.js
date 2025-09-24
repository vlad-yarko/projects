let i = 0
const func = setInterval(() => {
    switch (i) {
        case 5:
            clearInterval(func)
            break
        default:
            console.log("hello".toUpperCase())
            i++
    }
    // if (i !== 5) {
    //     console.log("hello".toUpperCase())
    //     i++
    // } else {
    //     clearInterval(func)
    // }
}, 1000)
