import { useState, useEffect } from 'react'


function Clock() {
    const [ time, setTime ] = useState(() => new Date())

    useEffect(() => {
        let interval = setInterval(() => setTime(new Date()), 1000)

        return () => {
            clearInterval(interval)
        }
    }, [])

    function returnTime() {
        let hours = String(time.getHours()).padStart(2, '0')
        let minutes = String(time.getMinutes()).padStart(2, '0')
        let seconds = String(time.getSeconds()).padStart(2, '0')
        return (
            `${hours}:${minutes}:${seconds}`
        )
    }

    return (
        <h1>{returnTime()}</h1>
    )

}


export default Clock
