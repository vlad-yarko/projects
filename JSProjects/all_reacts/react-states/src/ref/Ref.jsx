import React, { useRef, useEffect } from 'react'


export default function Ref() {

    const inputRef1 = useRef(null)
    const inputRef2 = useRef(null)

    // useEffect(() => {
    //     console.log('Render')
    //
    //     function handleBlur1() {
    //         inputRef1.current.style.backgroundColor = 'red'
    //     }
    //
    //     function handleBlur2() {
    //         inputRef2.current.style.backgroundColor = 'red'
    //     }
    //
    //     inputRef1.current.addEventListener('blur', handleBlur1)
    //     inputRef2.current.addEventListener('blur', handleBlur2)
    //
    //     return () => {
    //         inputRef1.current.removeEventListener('blur', handleBlur1)
    //         inputRef2.current.removeEventListener('blur', handleBlur2)
    //     }
    //
    // }, [])

    function refFocus1() {
        inputRef1.current.focus()
        inputRef1.current.style.backgroundColor = 'yellow'
    }

    function refFocus2() {
        inputRef2.current.focus()
        inputRef2.current.style.backgroundColor = 'yellow'
    }

    function refBlur1() {
        inputRef1.current.style.backgroundColor = 'red'
    }

    function refBlur2() {
        inputRef2.current.style.backgroundColor = 'red'
    }

    return (
        <>
            <button onClick={refFocus1}>Focus 1</button>
            <input ref={inputRef1} onBlur={refBlur1} style={{backgroundColor: 'red'}}/>
            <button onClick={refFocus2}>Focus 2</button>
            <input ref={inputRef2} onBlur={refBlur2} style={{backgroundColor: 'red'}}/>
        </>
    )
}
