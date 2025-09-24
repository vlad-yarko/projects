import {
    createBrowserRouter,
    createRoutesFromElements,
    Route
} from 'react-router-dom'

import Layout from "./Layout.jsx";
import Home from './components/Home/Home.jsx'
import About from "./components/About/About.jsx";
import User from './components/User/User.jsx'
import Error404 from './components/Error404/Error404.jsx'
import Fetch, { loadData } from './components/Fetch/Fetch.jsx'
import Query from './components/Query/Query.jsx'


const router = createBrowserRouter(
    createRoutesFromElements(
        <Route path='/' element={<Layout />}>
            <Route path='' element={<Home />}/>
            <Route path='about' element={<About />}/>
            <Route path='user/' element={<User />}>
                <Route path=':userId' element={<User />}/>
            </Route>
            <Route loader={loadData} path='fetch' element={<Fetch />}/>
            <Route path='query' element={<Query />}/>
            <Route path='*' element={<Error404 />}/>
        </Route>
    )
)


export default router
