const rootElement = ReactDOM.createRoot(document.getElementById('box'))
const newElement = React.createElement('div',
    {className: 'active'},
    React.createElement('h1', {onMouseOver: () => console.log('mouseOver1')}, "Heading1"),
    React.createElement('h1', { onMouseOver: () => console.log('mouseOver2')}, "Heading2")
)
rootElement.render(newElement)