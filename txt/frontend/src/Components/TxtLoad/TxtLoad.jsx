import { useState } from 'react'
import { useNavigate } from "react-router-dom";

function TxtLoad() {
    const navigation = useNavigate()
    const [ file, setFile ] = useState(null)

    const handleSubmit = async () => {

    }

    const changeFile = (event) => {
        setFile(event.target.files[0])
    }

    return (
        <div className='h-screen flex justify-center items-center'>
            <form onSubmit={handleSubmit}>
                <input type='file' onChange={changeFile}/>
                <button type='submit'>Load</button>
            </form>
        </div>
    )
}

export default TxtLoad
