function calculateAverage(numbers) {
    let sum = 0;
    for (let i = 0; i < numbers.length; i++) {
        sum += numbers[i];
    }
    if (numbers.length === 0) {
        return 0;
    }
    return sum / numbers.length;
}

const scores = [85, 90, 78, 92];
console.log("Average:", calculateAverage(scores));
console.log("Empty Average:", calculateAverage([]));
