const colors = ['red', 'yellow', 'green', 'blue']

const firstElement = document.createElement('h1')
const secondElement = document.createElement('h1')
const thirdElement = document.createElement('h1')

const box = document.getElementById('box')
const pear = document.getElementById('pear')


firstElement.textContent = 'first element'
secondElement.textContent = 'second element'
thirdElement.textContent = 'third element'
thirdElement.style.color = 'red'
thirdElement.id = 'third'
secondElement.style.color = 'red'


box.append(thirdElement)
box.prepend(firstElement)
box.insertBefore(secondElement, pear)

box.removeChild(pear)
box.removeChild(secondElement)



















// const apple = document.querySelector('#apple')
// apple.style.backgroundColor = 'red'
//
// const parent = apple.parentElement
//
// parent.lastElementChild.style.backgroundColor = 'green'
// const div1 = document.getElementById('div1')
//
// const lastElement = div1.lastElementChild
// const previousLastElement = lastElement.previousElementSibling
// const firstElement = div1.firstElementChild
// const nextFirstElement = firstElement.nextElementSibling
//
// firstElement.style.backgroundColor = 'red'
// nextFirstElement.style.backgroundColor = 'orange'
// previousLastElement.style.backgroundColor = 'yellow'
// lastElement.style.backgroundColor = 'green'


// const fruits = Array.from(document.getElementsByClassName('fruits'))
//
// const colors = ['red', 'yellow', 'green', 'blue']
//
// fruits.forEach((element, index, array) => {
//     element.style.backgroundColor = colors[Math.floor(Math.random() * (array.length + 1))]
// })

// fruit.style.backgroundColor = colors[Math.floor(Math.random() * (colors.length + 1))]

// for (let fruit of fruits) {
// //     fruit.style.backgroundColor = colors[Math.floor(Math.random() * (fruits.length + 1))]
// // }