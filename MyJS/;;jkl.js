const addHours = function(time, hours) {
    let newTime = time.getHours() + hours
    time.setHours(newTime)
    return time
}


const myTime = new Date()

console.log(addHours(myTime, 1))