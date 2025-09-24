const List = function() {
    const fruits = [
        {
            name: 'apple', id: 1
        },
        {
            name: 'pineapple', id: 2
        },
        {
            name: 'orange', id: 3
        }
    ]
    let liElements = fruits.map((element) => <li key={element.id}>
                                                                <b>{element.name}</b>&nbsp;
                                                                {element.id}</li>)
    return (
        <ul>
            {liElements}
        </ul>
    )
}

export default List