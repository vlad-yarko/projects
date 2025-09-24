import { useEffect, useState } from "react";
import { useLocation } from "react-router-dom";

function TxtShow() {
    const location = useLocation()
    const data = location.state
    const [ content, setContent ] = useState('')

    useEffect(() => {
        if (data) {
            setContent(data.content)
        }
    }, [])


    return (
        <div className='h-screen flex justify-center items-center'>
            <h1 className='text-amber-600 text-[200%] p-9 border-4 rounded-[20px] border-amber-600'>
                {content    }
            </h1>
        </div>
    )
}

export default TxtShow
