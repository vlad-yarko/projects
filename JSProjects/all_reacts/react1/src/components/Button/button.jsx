import PropType from 'prop-types'
import '../../css/button.css'


export default function Student({ name, age, isBastard }) {
    return (
        <>
            <h1 className='active'>Name: { name }</h1>
            <h1>Age: { age }</h1>
            <h1>Is Bastard: { isBastard ? 'Yes' : 'No' }</h1>
        </>
    )
}

Student.protTypes = {
    name: PropType.string,
    age: PropType.number,
    isBastard: PropType.bool
}

Student.defaultProps = {
    name: "HUI",
    age: 5,
    isBastard: true
}
