import { useEffect } from "react";
import { useSearchParams } from 'react-router-dom'


export default function Query() {

    const [ searchParams, setSearchParams ] = useSearchParams()

    useEffect(() => {
        if (!searchParams.get('name') || !searchParams.get('age')) {
            handleClick()
        }
    }, [])

    function handleClick() {
        setSearchParams({...searchParams,
            name: 'Vlad',
            age: 15
        })
    }

    return (
        <>
            <h1>Age: {searchParams.get('age')}</h1>
            <h1>Name : {searchParams.get('name')}</h1>
            <button onClick={handleClick}>Set default params</button>
        </>
    )
}