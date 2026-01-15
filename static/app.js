// API endpoint (cannot be reassigned). Please change api gateway url Create api gw and map it
const API_URL = "https://b08nnakm.execute-api.eu-west-2.amazonaws.com/order";

// Cart and total (can be updated)
let cart = [];
let total = 0;

// Add an item to the cart
function addToCart(name, price) {
  cart.push({ name, price });
  total += price;
  renderCart(); // Update UI
}

// Render cart items and total
function renderCart() {
  const cartEl = document.getElementById("cart");
  cartEl.innerHTML = ""; // Clear existing items

  cart.forEach(item => {
    const li = document.createElement("li"); // Create list element
    li.textContent = `${item.name} - $${item.price}`; // Set text
    cartEl.appendChild(li); // Add to DOM
  });

  document.getElementById("total").textContent = total; // Update total
}

// Place the order by sending POST to API Gateway
function placeOrder() {
  if (cart.length === 0) {
    alert("Your cart is empty!");
    return;
  }

  fetch(API_URL, {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify({ items: cart, total: total })
  })
  .then(res => {
    console.log("HTTP response status:", res.status); // Debug status
    return res.json(); // Parse response JSON
  })
  .then(data => {
    console.log("Response data:", data); // Debug response
    if (data.orderId) {
      alert("Order placed! ID: " + data.orderId);
      cart = [];
      total = 0;
      renderCart();
    } else {
      alert("Order failed: no orderId returned.");
    }
  })
  .catch(err => {
    console.error("Fetch error:", err); // Print full error
    alert("Error placing order. Check console for details.");
  });
}
