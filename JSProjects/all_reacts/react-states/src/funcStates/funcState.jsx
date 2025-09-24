import {use, useState} from 'react'

function FuncState() {
    const [ counter, setCounter ] = useState(() => 0)
    const [ person, setPerson ] = useState({name: 'Vlad', age: 0})

    const increment = () => {
        return setCounter(prevState => prevState + 1)
    }
    const decrement = () => {
        return setCounter(prevState => {
            let newValue = 0
            if (prevState !== 0) {
                newValue = prevState - 1
            }
            return newValue
        })
    }
    const reset = () => {
        return setCounter(0)
    }

    const incrementAge = () => {
        return setPerson(prevState => ({ ...prevState, age: prevState.age + 1 }))
    }

    return (
        <>
            <button onClick={increment}>Increment</button>
            <button onClick={decrement}>Decrement</button>
            <button onClick={reset}>Reset</button>
            <h1>Click: {counter}</h1><br></br>
            <button onClick={incrementAge}>Increment age</button>
            <h1>Name: {person.name}</h1>
            <h1>Age: {person.age}</h1>
        </>
    )
}

export default FuncState
