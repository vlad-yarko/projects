import {
    createBrowserRouter,
    createRoutesFromElements,
    Route
} from 'react-router-dom'
import Layout from "./Components/Layout/Layout.jsx";
import TxtLoad from "./Components/TxtLoad/TxtLoad.jsx";
import Home from './Components/Home/Home.jsx'
import TxtShow from "./Components/TxtShow/TxtShow.jsx";
import Error from "./Components/Error/Error.jsx";


const router = createBrowserRouter(
    createRoutesFromElements(
        <Route path='/' element={<Layout />}>
            <Route path='' element={<Home />}/>
            <Route path='/txt/load/' element={<TxtLoad />}/>
            <Route path='/txt/show/' element={<TxtShow />}/>
            <Route path='*' element={<Error />}/>
        </Route>
    )
)

export default router
