import { useState, useRef } from 'react'

function Form() {

    const [ username, setUsername ] = useState('')
    const inputField = useRef(null)
    const passwordField = useRef(null)

    function submitHandler(formData) {
        event.preventDefault()
        let formDataObject = Object.fromEntries(formData)
        let newUsername = formDataObject.username
        setUsername(newUsername)
        inputField.current.value = ''
        passwordField.current.value = ''
    }

    return (
        <>
            <h1>Hello {username}</h1>
            <form action={submitHandler} method='POST'>
                <label htmlFor='username'>Username: </label><input id='username' name='username' ref={inputField} type='text'/>
                <label htmlFor='password'>Password: </label><input id='password' name='password' ref={passwordField} type='password'/><br />
                <button type='submit'>Submit</button>
            </form>
        </>
    )
}


export default Form
