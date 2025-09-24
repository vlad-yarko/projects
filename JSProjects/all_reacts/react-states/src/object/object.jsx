import {useState} from "react";
import './object.css'


function Button(props) {

    const [ className, setClassName ] = useState('inactive')
    const [ buttonText, setButtonText ] = useState('Show')

    function list(event) {
        if (event.target.textContent === 'Show') {
            setClassName('active')
            setButtonText('Hide')
        } else {
            setClassName('inactive')
            setButtonText('Show')
        }
    }

    function elements() {
        return props.cars.map((element, index) => {
            return <li key={index}>{element.mark} {element.model} {element.year}</li>
        })
    }

    return (
        <>
            <button id='showCars' onClick={list}>{buttonText}</button>
            <ul className={className}>
                {elements()}
            </ul>
        </>
    )
}


export default function ObjectArray() {

    const [ cars, setCars ] = useState([])
    const [ carYear, setCarYear ] = useState(new Date().getFullYear())
    const [ carMark, setCarMark ] = useState('')
    const [ carModel, setCarModel ] = useState('')

    function addCar(event) {
        let isCorrectCar = true
        let currentYear = new Date().getFullYear()

        if (carYear < 1886 || carYear > currentYear) {
            document.getElementById('year').textContent = 'Asshole, this year is incorrect'
            event.target.value = currentYear
            isCorrectCar = false
        } else {
            document.getElementById('year').textContent = ''
        }
        console.log(carMark)
        if (!carMark) {
            document.getElementById('mark').textContent = "Fucking bastard, the mark of the car can't be empty"
            isCorrectCar = false
        } else {
            document.getElementById('mark').textContent = ''
        }
        if (!carModel) {
            document.getElementById('model').textContent = "Son of a bitch, the mark of the car can't be empty"
            isCorrectCar = false
        } else {
            document.getElementById('model').textContent = ''
        }

        if (isCorrectCar) {
            setCars(c => [ ...c, {
                year: carYear,
                mark: carMark,
                model: carModel
            } ])
            setCarYear(new Date().getFullYear())
            setCarMark('')
            setCarModel('')
        }
    }

    function changeYear(event) {
        let newYear = event.target.value
        if (newYear < 1886 || newYear > new Date().getFullYear()) {
            document.getElementById('year').textContent = 'Asshole, this year is incorrect'
        } else {
            document.getElementById('year').textContent = ''
        }
        setCarYear(newYear)
    }

    function changeMark(event) {
        setCarMark(event.target.value)
    }

    function changeModel(event) {
        setCarModel(event.target.value)
    }

    return (
        <>
            <label>Year</label><input value={carYear} type='number' onChange={changeYear} />
            <h6 id='year' className='error'></h6>
            <label>Mark</label><input value={carMark} type='text' onChange={changeMark} />
            <h6 id='mark' className='error'></h6>
            <label>Model</label><input value={carModel} type='text' onChange={changeModel} /><br/>
            <h6 id='model' className='error'></h6>
            <button onClick={addCar}>Add car to collection</button>
            <Button cars={cars}/>
        </>
    )
}
