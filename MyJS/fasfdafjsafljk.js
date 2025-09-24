// function func1(callback) {
//     setTimeout(
//         () => {
//             console.log('func1')
//         },
//         // callback,
//         2000
//     )
// }
//
// function func2(callback) {
//     setTimeout(
//         () => {
//             console.log('func2')
//         },
//         // callback,
//         2000
//     )
// }
//
// function func3(callback) {
//     setTimeout(
//         () => {
//             console.log('func3')
//         },
//         // callback,
//         2000
//     )
// }
//
// func1()
// func2()
// func3()

// Callback hell

function func1(callback) {
    setTimeout(
        () => {
            console.log('func1')
            callback()
        },
        2000
    )
}

function func2(callback) {
    setTimeout(
        () => {
            console.log('func2')
            callback()
        },
        2000
    )
}

function func3(callback) {
    setTimeout(
        () => {
            console.log('func3')
            callback()
        },
        2000
    )
}

func1(
    () => {func2(
        () => {
            func3(
                () => {
                    console.log('Funcs are done')
                }
            )
        }
    )}
)