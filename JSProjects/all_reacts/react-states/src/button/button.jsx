import imageUrl from '../assets/logo192.png'

export default function Button() {
    const clickFunc = function(event) {
        console.log(`${event.target.textContent} clicked`)
    }
    return (
        <>
            <button onDoubleClick={(event) => clickFunc(event)}>Jojo</button>
            <img src={imageUrl} />
        </>
    )
}