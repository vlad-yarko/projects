import { useContext } from "react";
import './style.css'
import ColorContext from './ColorContext.js'


function Comp4() {

    const { color, setColor } = useContext(ColorContext)

    return (
        <div className='box' style={{borderColor: color}}>
            <h1>Component 4</h1>
        </div>
    )
}


export default Comp4
