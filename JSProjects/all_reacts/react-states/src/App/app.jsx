import { Component } from 'react'

export default class App extends Component {
    constructor(props) {
        super(props)
        this.state = {
            counter: 0,
            text: ''
        }

        this.changeText = this.changeText.bind(this)

    }

    render() {
        return (
            <>
                <button onClick={this.incrementCounter}>+1</button>
                <h1>Counter: {this.state.counter}</h1>
                <label htmlFor='input'>Text</label><input id='input' type='text' onChange={this.changeText}/>
                <h1>{this.state.text}</h1>
            </>
        )
    }

    incrementCounter = () => {
        this.setState((prevState, props) => {
            return {
                counter: prevState.counter + 1
            }
        }, () => console.log(this.state.counter))
    }

    changeText(event) {
        let newValue = event.target.value
        this.setState({
            text: newValue
        })
    }
}