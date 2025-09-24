import React from 'react'
import { createRoot } from "react-dom/client";
import PropType from 'prop-types'

import Student from './components/Button/button.jsx'



const box = createRoot(document.getElementById('box'))


class App extends React.Component {
    render() {
        let { name, age, isBastard } = this.props
        return (
            <>
                <Student name={name} age={age} isBastard={isBastard}/>
            </>
        )
    }
}

App.propTypes = {
    name: PropType.string,
    age: PropType.number,
    isBastard: PropType.bool
}


box.render(<App name="Vlad" isBastard={false}/>)