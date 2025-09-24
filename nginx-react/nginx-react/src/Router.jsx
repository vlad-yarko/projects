import {
	createRoutesFromElements,
	createBrowserRouter,
	Route,
} from 'react-router-dom'
import Layout from './components/Layout'


const router = createBrowserRouter(
	createRoutesFromElements(
		<Route path='/' element={<Layout />}>
			<Route path="" element={<Home />}/>
			<Route path="/apple" element={<Apple />}/>
			<Route path="/potato" element={<Home />}/>
		</Route>
	)
)

export default router
