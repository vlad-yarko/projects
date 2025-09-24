const choices = ['rock', 'paper', 'scissors']

const userChoice = document.getElementById('userChoise')
const botChoice = document.getElementById('botChoice')
const result = document.getElementById('result')


function game(action) {
    const botC = choices[Math.floor(Math.random() * 3)]
    let res
    if (
        botC === 'paper' && action === 'rock'
        || botC === 'rock' && action === 'scissors'
        || botC === 'scissors' && action === 'paper'
    ) {
        res = 'Loose'
    } else if (botC === action) {
        res = 'Tie'
    } else {
        res = 'Win'
    }
    userChoice.textContent = `User choice: ${action}`
    botChoice.textContent = `Bot choice: ${botC}`
    result.textContent = res
}