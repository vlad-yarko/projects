import { useContext } from "react";
import './style.css'
import Comp3 from "./Comp3.jsx";
import ColorContext from './ColorContext.js'


function Comp2() {

    const { color, setColor } = useContext(ColorContext)

    return (
        <div className='box' style={{borderColor: color}}>
            <h1>Component 2</h1>
            <Comp3 />
        </div>
    )
}


export default Comp2
