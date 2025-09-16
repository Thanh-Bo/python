let cart = [];
let totalPrice = 0;

// Function to add items to the cart
function addToCart(book, price, quantity) {
    const bookIndex = cart.findIndex(item => item.book === book);
    if (bookIndex !== -1) {
        cart[bookIndex].quantity += parseInt(quantity);
    } else {
        cart.push({ book, price, quantity: parseInt(quantity) });
    }
    updateCart();
}

// Function to remove items from the cart
function removeFromCart(index) {
    cart.splice(index, 1);
    updateCart();
}

// Function to update cart display and total price
function updateCart() {
    const cartItems = document.getElementById('cart-items');
    const totalPriceElement = document.getElementById('total-price');
    cartItems.innerHTML = '';   
    totalPrice = 0; 

    cart.forEach((item, index) => {
        const li = document.createElement('li');
        li.innerHTML = `${item.book} - $${item.price} x ${item.quantity} 
                        <button onclick="removeFromCart(${index})">Remove</button>`;
        cartItems.appendChild(li);
        totalPrice += item.price * item.quantity;
    });

    totalPriceElement.textContent = totalPrice;
}

// Function to search books
function searchBooks() {
    const query = document.getElementById('search-bar').value.toLowerCase();
    const books = document.getElementsByClassName('book');

    Array.from(books).forEach(book => {
        const title = book.getAttribute('data-title').toLowerCase();
        const author = book.getAttribute('data-author').toLowerCase();

        if (title.includes(query) || author.includes(query)) {
            book.style.display = 'block';
        } else {
            book.style.display = 'none';
        }
    });
}

// Function to checkout
function checkout() {
    if (cart.length === 0) {
        alert('Your cart is empty!');
    } else {
        alert(`Thank you for your purchase! Total: $${totalPrice}`);
        cart = [];
        updateCart();
    }
}
