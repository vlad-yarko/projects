function App() {

  return (
      <>
          <nav className=''>
              <ul>
                  <li>Home</li>
                  <li>Login</li>
                  <li>Hui</li>
              </ul>
          </nav>
          <h1 className='text-[30%]'>Form</h1>
          <form>
              <label htmlFor='username'>Username</label><input id='username' type='text'/>
              <label htmlFor='password'>Username</label><input id='password' type='password'/>
              <button>Submit</button>
          </form>
      </>
  )
}

export default App
