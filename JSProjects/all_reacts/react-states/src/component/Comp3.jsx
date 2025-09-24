import { useContext } from "react";
import './style.css'
import Comp4 from "./Comp4.jsx";
import ColorContext from './ColorContext.js'


function Comp3() {

    const { color, setColor } = useContext(ColorContext)

    return (
        <div className='box' style={{borderColor: color}}>
            <h1>Component 3</h1>
            <Comp4 />
        </div>
    )
}


export default Comp3
