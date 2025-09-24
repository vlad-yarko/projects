import { useLocation } from "react-router-dom";

function TxtShow() {
    const location = useLocation()
    const data = location.state

    return (
        <div className='h-screen flex justify-center items-center'>
            <h1 className='text-amber-600 text-[200%] p-9 border-4 rounded-[20px] border-amber-600'>
                {data.text}
            </h1>
        </div>
    )
}

export default TxtShow
