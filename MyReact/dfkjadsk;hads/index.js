
const className = 'active'
const box = ReactDOM.createRoot(document.getElementById('box'))
const elements = <React.Fragment>
    <h1 onMouseOver={() => console.log('Hello1')}>Hello1</h1>
    <h1 onClick={() => console.log("Hello2")}>Hello2</h1>
</React.Fragment>


box.render(elements)