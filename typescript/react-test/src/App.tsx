import { useState } from 'react'
import './App.css'

function App() {
  const [count, setCount] = useState(0)

  return (
    <div>
      <h1> Hello from openSUSE!</h1>
      <p>Counter: {count}</p>
      <button onClick={() => setCount(count +1)} >
        Increment
      </button>
    </div>
  )
}

export default App
