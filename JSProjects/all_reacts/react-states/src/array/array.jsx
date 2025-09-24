import {useState} from 'react'

function ArrayComponent() {
    const [ fruits, setFruits ] = useState(() => ['apple', 'banana', 'orange'])

    function removeFruit(index) {
        let newFruits = [ ...fruits ]
        newFruits.splice(index, 1)
        setFruits(newFruits)
    }

    function addFruit() {
        let newValue = document.getElementById('fruit').value
        if (newValue) {
            setFruits(prevFruits => [...prevFruits, newValue])
            document.getElementById('fruit').value = ''
        }
    }

    return (
        <>
            <ul>
                {fruits.map((element, index) => {
                    return <li key={index} onClick={() => {removeFruit(index)}}>{element}</li>
                })}
            </ul>
            <input id='fruit' type='text'/>
            <button onClick={addFruit}>Add</button>
        </>
    )
}

export default ArrayComponent
