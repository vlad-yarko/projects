import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import App from './App/app.jsx'
import List from './list/list.jsx'
import Button from "./button/button.jsx";
import FuncState from './funcStates/funcState.jsx'
import Element from './element/element.jsx'
// import Picker from './picker/picjer.jsx'
import ArrayComponent from "./array/array.jsx";
import ObjectArray from "./object/object.jsx";
import Effect from "./effect/effect.jsx";
import CleanEffect from "./cleanEffect/cleaneffect.jsx";
import Clock from "./clock/clock.jsx";
import Comp1 from "./component/Comp1.jsx";
import Comp2 from "./component/Comp2.jsx";
import Comp3 from "./component/Comp3.jsx";
import Comp4 from "./component/Comp4.jsx";
import Ref from './ref/Ref.jsx'
import Form from './form/Form.jsx'
import Memo from "./memo/Memo.jsx";

createRoot(document.getElementById('root')).render(
  <StrictMode>
    {/*<App />*/}
    {/*<List />*/}
    {/*<Button />*/}
    {/*<FuncState />*/}
    {/*<Element />*/}
    {/*<Picker />*/}
    {/*<ArrayComponent />*/}
    {/*<ObjectArray/>*/}
    {/*<Effect />*/}
    {/*<CleanEffect />*/}
    {/*<Clock />*/}
    {/*<Comp1 />*/}
    {/*<Ref />*/}
    {/*<Form />*/}
    <Memo />
  </StrictMode>,
)
