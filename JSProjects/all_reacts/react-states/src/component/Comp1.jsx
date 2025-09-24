import { useState } from "react";
import './style.css'
import Comp2 from "./Comp2.jsx";
import ColorContext from "./ColorContext.js";


function Comp1() {

    const [color, setColor] = useState('green')

    function switchColor() {
        setColor(prevColor => prevColor === 'red' ? 'green' : 'red')
    }

    return (
        <>
            <button onClick={switchColor}>Switch color</button>
            <div className='box' style={{borderColor: color}}>
                <h1>Component 1</h1>
                <ColorContext.Provider value={{color, setColor}}>
                    <Comp2/>
                </ColorContext.Provider>
            </div>
        </>
    )
}


export default Comp1
