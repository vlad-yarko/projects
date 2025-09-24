import { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";

import api from "../../api.js";

function TxtLoad() {
    const navigate = useNavigate()
    const [ file, setFile ] = useState(null)
    const [ error, setError ] = useState('')

    const handleSubmit = async (event) => {
        event.preventDefault()
        const formData = new FormData()
        formData.append('file', file)
        let resp
        console.log(file)
        try {
            resp = await api.post('/txt/send', formData)
            setError('')
            navigate('/txt/show/', {state: {content: resp.data.content}})
        } catch (error) {
            if (error.response.status === 422) {
                setError(<h1
                    className='text-red-600 text-[100%] p-0 m-0'>File
                    is incorrect</h1>)
            } else {
                navigate('/page_does_not_exist')
            }
        }

    }

    const changeFile = (event) => {
        setFile(event.target.files[0])
    }

    return (
        <div className='text-center flex items-center justify-center'>
            <form onSubmit={handleSubmit}
                  className='bg-yellow-50 mt-30 w-1/2 text-amber-600 text-[200%] p-9 border-4 rounded-[20px] border-amber-600 pb-30'>
                <input id='userFile' type='file' onChange={changeFile}
                       className='border-2 rounded-[20px] p-4 bg-emerald-300'/><br/>
                <button type='submit' className='mb-5 mt-20 bord    er-2 rounded-[20px] p-4 bg-emerald-300'>Load
                </button>
                {error}
            </form>
        </div>
    )
}

export default TxtLoad
