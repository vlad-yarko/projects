import {useLoaderData} from 'react-router-dom'


export default function Fetch() {

    const data = useLoaderData()
    console.log(data)

    return (
        <>
            <pre>
                {JSON.stringify(data)}
            </pre>
        </>
    )
}


export async function loadData() {
    const response = await fetch('https://jsonplaceholder.typicode.com/posts/1')
    return await response.json()
}
