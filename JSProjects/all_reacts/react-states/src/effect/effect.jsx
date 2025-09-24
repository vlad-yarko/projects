import { useEffect, useState } from 'react'


function Effect() {

    const [ counter, setCounter ] = useState(() => 0)
    const [ color, setColor ] = useState(() => 'green')

    useEffect(() => {
        document.title = `${counter} - ${color}`
    }, [counter, color])

    return (
        <>
            <h1 style={{color: color}}>{counter}</h1>
            <button onClick={() => setCounter(prevCounter => prevCounter + 1)}>Increment</button>
            <button onClick={() => setColor(prevColor => prevColor === 'green' ? 'red' : 'green')}>Change color</button>
        </>
    )

}


export default Effect
