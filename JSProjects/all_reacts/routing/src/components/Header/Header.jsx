import { Link, NavLink } from 'react-router-dom'
import './style.css'

export default function Header() {
    return (
        <>
            <NavLink to='/' className={({ isActive }) => isActive ? 'active' : 'inactive'}>Home</NavLink><br/>
            <NavLink to='/about' className={({ isActive }) => isActive ? 'active' : 'inactive'}>About</NavLink>
            <NavLink to='/fetch' className={({ isActive }) => isActive ? 'active' : 'inactive'}>Fetch</NavLink>
            <h1>Header</h1>
            <Link to='/about'><button>About button</button></Link>
        </>
    )
}