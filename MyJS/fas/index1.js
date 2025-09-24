const subRes = document.getElementById('subscribeResult')
const payRes = document.getElementById('paymentResult')
const subscribe = document.getElementById('subscribe')
const payMas = document.getElementById('paymentMaster')
const payPal = document.getElementById('paymentPayPal')
const submit = document.getElementById('submit')
const payMasL = document.getElementById('paymentMasterL')
const payPalL = document.getElementById('paymentPayPalL')


const paymentMethods = [payMas, payPal]
const paymentNames = [payMasL, payPalL]


submit.onclick = () => {
    let s
    let pay
    if (subscribe.checked) {
        s = 'You are subscribed'
    } else {
        s = 'You are not subscribed'
    }
    let flag = false
    let i = 0
    for (let element of paymentMethods) {
        if (element.checked) {
            pay = paymentNames[i].textContent
            flag = true
            break
        }
        i++
    }
    if (!flag) {
        pay = 'You did not do payment methods'
    }
    subRes.textContent = s
    payRes.textContent = pay
}