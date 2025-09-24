import { useState } from 'react'

function Element() {
    const [ inputValue, setInputValue ] = useState('text')
    const [ radioValue, setRadioValue ] = useState('Delivery')

    const changeValue = (event) => setInputValue(event.target.value)

    const changeRadio = event => setRadioValue(event.target.value)

    return (
        <>
            <textarea value={inputValue} onChange={changeValue}/>
            <h1>{ inputValue }</h1>
            <label>Delivery</label><input type='radio' checked={radioValue === 'Delivery'} name='radio' onChange={changeRadio} value='Delivery'/>
            <label>Pick up</label><input type='radio' checked={radioValue === 'Pick up'} name='radio' onChange={changeRadio} value='Pick up'/>
            <h1>Selected option: { radioValue }</h1>
        </>
    )
}

export default Element