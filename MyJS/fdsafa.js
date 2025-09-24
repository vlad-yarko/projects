setTimeout((a, b) => console.log(a + b), 2000, 5, 5)

setTimeout(message => console.log(message), 2000, "Hello bo sinn")

const greetFunc = (message) => {
    done_message = message + '!!!!!'
    return done_message
}

console.log(greetFunc('Hello'))