const myError = () => {
    throw new Error("This is my error bro")
}

console.log("FSDF")

try {
    myError()
} catch (error) {
    console.error(error)
    console.log(error.message)
}


console.log("Yep")