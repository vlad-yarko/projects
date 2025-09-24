import { useState, useEffect } from "react";
import { Card } from 'antd'
import axios from 'axios'

const api = axios.create(
    {
        baseURL: 'http://localhost:8000'
    }
)

function App() {

    const [ data, setData ] = useState(null)

    async function getCurrency() {
        const response = await api.get('/currencies')
        return response.data
    }

    useEffect(() => {
        async function fetchData(){
            const currency = await getCurrency()
            setData(currency)
        }
        fetchData()
        console.log(data)
    }, [])

  return (
       <>
            <h1 className='text-center'>Hello</h1>
            <div className='items-center'>
                <Card className='w-1/2' title={
                    <div>
                        <img src='https://s2.coinmarketcap.com/static/img/coins/64x64/1.png' alt='hui'/>
                        <span>Bitcoin</span>
                    </div>
                }>
                    {data ? <pre>{JSON.stringify(data)}</pre>: <span>loading</span>}
                </Card>
            </div>
       </>
  )
}

export default App
