import { createRoot } from 'react-dom/client'
import { Header } from './header.jsx'
import Body from './body.jsx'
import { Footer } from './footer.jsx'


const box = createRoot(document.getElementById('box'))


function App() {
    return (
        <>
            <Header />
            <Body />
            <Footer />
        </>
    )
}


box.render(<App></App>)