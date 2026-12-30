function addTotal(price, tax) {
    // Convert both inputs to numbers before adding
    const total = Number(price) + Number(tax);
    return total;
}

function printReceipt(price, tax) {
    const result = addTotal(price, tax);
    console.log("Item price:", price);
    console.log("Tax:", tax);
    console.log("Total price:", result);
}

const itemPrice = "100";
const itemTax = 15;
printReceipt(itemPrice, itemTax);
