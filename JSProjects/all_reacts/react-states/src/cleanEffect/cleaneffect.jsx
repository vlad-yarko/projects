import {useEffect, useState} from "react";


function CleanEffect() {

    const [width, setWidth] = useState(window.innerWidth)
    const [height, setHeight] = useState(window.innerHeight)

    useEffect(() => {
        window.addEventListener('resize', changeWindowSize)
        console.log('add')

        return () => {
            window.removeEventListener('resize', changeWindowSize)
        }
    })


    function changeWindowSize() {
        setWidth(window.innerWidth)
        setHeight(window.innerHeight)
    }

    return (
        <>
            <h1>Current width: {width}</h1>
            <h1>Current height: {height}</h1>
        </>
    )

}

export default CleanEffect
