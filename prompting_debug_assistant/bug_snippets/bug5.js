function addTotal(price, tax) {
    return price + tax;
}

const itemPrice = "100";
const itemTax = 15;
console.log("Total price:", addTotal(itemPrice, itemTax));
