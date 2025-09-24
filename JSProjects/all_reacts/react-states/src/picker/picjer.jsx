import { useState } from 'react'

function Picker() {

    const [ color, setColor ] = useState(() => '#FFFFFF')

    const changeColor = event => {
        setColor(event.target.value)
    }

    return (
        <>
            <h1 style={
                {backgroundColor: color}
            }>Current color hex: {color}</h1>
            <label>Color picker</label><input type='color' value={color} onChange={changeColor}/>
        </>
    )
}

export default Picker
