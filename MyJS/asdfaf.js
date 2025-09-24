class MyArray extends Array {
    sum() {
        const sumOfArray = this.reduce((element, variable) => variable += element, 0)
        return sumOfArray
    }
}


const array1 = new MyArray(1, 2, 3, 4)

console.log(array1.sum())