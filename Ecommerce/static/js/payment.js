document.addEventListener('DOMContentLoaded', () => {
  const checkoutItemsDiv = document.getElementById('checkout-items');
  const checkoutTotalDiv = document.getElementById('checkout-total');
  const cartInput = document.getElementById('cart-data');
  const payButton = document.getElementById('pay-button');

  let cart = JSON.parse(localStorage.getItem('cart')) || [];

  function updateCartDisplay() {
    checkoutItemsDiv.innerHTML = '';
    checkoutTotalDiv.innerHTML = '';

    if (cart.length === 0) {
      checkoutItemsDiv.innerHTML = '<p>Your cart is empty.</p>';
      payButton.textContent = "Add items to pay";

      // Redirect to smartphone page when clicked
      payButton.onclick = () => {
        window.location.href = "/smartphone/";  // replace with your URL if different
      };

      cartInput.value = "";
      return;
    }

    // If cart has items, show details and enable payment
    let total = 0;
    cart.forEach(item => {
      total += item.price * item.quantity;
      checkoutItemsDiv.innerHTML += `<p>${item.name} x ${item.quantity} = ৳${item.price * item.quantity}</p>`;
    });

    checkoutTotalDiv.innerHTML = `<p><strong>Total:</strong> ৳${total}</p>`;
    cartInput.value = JSON.stringify(cart);
    payButton.disabled = false;
    payButton.textContent = "Confirm & Pay";
    payButton.onclick = null; // remove redirect if cart has items
  }

  updateCartDisplay();
});
