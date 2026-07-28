import {useState, useEffect} from 'react'
import './App.css'

function App (){
  const [items, setItems] = useState([])
  const [title, setTitle] = useState('')
  const [type, setType] = useState('movie')
  const [status, setStatus] = useState('wishlist')
  const [rating, setRating] = useState('')


  const fetchItem = ()=>{
    fetch('http://127.0.0.1:5000/wishlist', { cache:'no-store'})
    .then(response => {
      if (response.status == 404) {
        setItems([])
        return null
      }
      return response.json()
    })
    .then(data => {
      if (data){
        setItems(data)
      }
    })
    .catch(error => console.error('Error fetching data', error))
  }

  useEffect(() => {
    fetchItem()
    },[])

    const handelDelete = (id) =>{
      fetch(`http://127.0.0.1:5000/delete/${id}`,{
        method:'DELETE'
      })
      .then(response=>response.json())
      .then(()=>{
        fetchItem()
      })
      .catch(error => console.error('Error deleting item:', error))
      
    }

    const handleSubmit =(e) => {
      e.preventDefault()

      fetch('http://127.0.0.1:5000/items',{
        method: 'POST', 
        headers: {'Content-type':'application/json'},
        body:JSON.stringify({title:title, type:type, status:status, rating: rating === '' ? null : Number(rating)})
      })
      .then(response =>response.json())
      .then(()=>{
        setTitle('')
        setStatus('wishlist')
        setRating('')
        fetchItem() 
      })
      .catch(error => console.error('Error adding item:', error))
    }

  return(
    <div>
      <h1>My movie & Book list</h1>
      <form onSubmit={handleSubmit} className='wishlist-form'>
        <input type="text" placeholder="Title" value={title} onChange={(e)=>setTitle(e.target.value)}/>

        <select value={type} onChange={(e)=>setType(e.target.value)}>
          <option value="movie">Movie</option>
          <option value="Book">Book</option>
        </select>

        <select value={status} onChange={(e)=>setStatus(e.target.value)}>
          <option value="wishlist">To watch/Read</option>
          <option value="completed">Completed</option>
        </select>

        <input type="number" placeholder="Rating(1-5)" min="1" max="5" value={rating} onChange={(e)=>setRating(e.target.value)}/>

        <button type="submit">Add</button>
      </form>


      <ul>
        {items.map((item,index)=> (
          <li key={index}>
            {item.title}-{item.type} - Rating:{item.rating ?? 'Not rated'}
            <button onClick={() => handelDelete(item.id)}>Delete</button>
          </li>
        )
      )}
      </ul>
    </div>
  )
}

export default App