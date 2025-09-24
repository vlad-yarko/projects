const iteration = cycle => {
    let i = 1
    for (; i <= cycle; i++) {
        i % 2 === 0 ? console.log('Even') : console.log('Odd')
    }
}

iteration(10)