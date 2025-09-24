import React from 'react'
import { useParams } from "react-router-dom";


export default function User() {

    const {userId} = useParams()

    const [id, setId] = React.useState('no id')


    React.useEffect(() => {
        console.log(userId)
        if (!userId) {
            setId('no id')
        } else {
            setId(userId)
        }
    }, [])

    return (
        <>
            <h1>User id is {id}</h1>
        </>
    )
}