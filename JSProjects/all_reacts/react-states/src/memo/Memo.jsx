import { useState, useRef } from 'react'

function Memo() {

    const inputField = useRef(null)

    function handleKey(event) {
        if (inputField) {
            if (event.ctrlKey && event.key === 'a') {
                alert('Ctrl and a was pressed')
            }
        }
    }

    return (
        <>
            <h1>Hello</h1>
            <input onKeyDown={handleKey} ref={inputField}/>
        </>
    )

}


export default Memo
