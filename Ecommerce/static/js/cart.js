document.addEventListener('DOMContentLoaded', () => {
  const cartPageItemsDiv = document.getElementById('cart-page-items');
  const cartPageTotalDiv = document.getElementById('cart-page-total');
  const clearCartBtn = document.getElementById('clear-cart-btn');

  const analysisItems = document.getElementById('analysis-items');
  const analysisTotal = document.getElementById('analysis-total');
  const analysisAverage = document.getElementById('analysis-average');

  // Load cart from localStorage
  let cart = JSON.parse(localStorage.getItem('cart')) || [];

  // Render cart page
  function renderCartPage() {
    cartPageItemsDiv.innerHTML = '';
    cartPageTotalDiv.innerHTML = '';

    if (cart.length === 0) {
      cartPageItemsDiv.innerHTML = '<p class="empty-cart">Your cart is empty.</p>';
      analysisItems.textContent = 0;
      analysisTotal.textContent = 0;
      analysisAverage.textContent = 0;
      return;
    }

    let totalItems = 0;
    let totalPrice = 0;

    cart.forEach((item, index) => {
      totalItems += item.quantity;
      totalPrice += item.price * item.quantity;

      const div = document.createElement('div');
      div.classList.add('cart-item-page');
      div.innerHTML = `
        <p>${item.name} - ৳${item.price}</p>
        <div class="qty-controls">
          <button class="decrease" data-index="${index}">-</button>
          <span>${item.quantity}</span>
          <button class="increase" data-index="${index}">+</button>
          <button class="remove-item" data-index="${index}">Remove</button>
        </div>
      `;
      cartPageItemsDiv.appendChild(div);
    });

    cartPageTotalDiv.innerHTML = `
      <p><strong>Total Items:</strong> ${totalItems}</p>
      <p><strong>Total Price:</strong> ৳${totalPrice}</p>
    `;

    // Update analysis stats
    if (analysisItems && analysisTotal && analysisAverage) {
      analysisItems.textContent = totalItems;
      analysisTotal.textContent = totalPrice;
      analysisAverage.textContent = (totalItems > 0) ? (totalPrice / totalItems).toFixed(2) : 0;
    }

    // Save updated cart to localStorage
    localStorage.setItem('cart', JSON.stringify(cart));

    // --------------------------
    // Quantity and Remove Buttons
    // --------------------------
    cartPageItemsDiv.querySelectorAll('.increase').forEach(btn => {
      btn.addEventListener('click', () => {
        cart[btn.dataset.index].quantity++;
        renderCartPage();
      });
    });

    cartPageItemsDiv.querySelectorAll('.decrease').forEach(btn => {
      btn.addEventListener('click', () => {
        const idx = btn.dataset.index;
        if (cart[idx].quantity > 1) cart[idx].quantity--;
        else cart.splice(idx, 1);
        renderCartPage();
      });
    });

    cartPageItemsDiv.querySelectorAll('.remove-item').forEach(btn => {
      btn.addEventListener('click', () => {
        cart.splice(btn.dataset.index, 1);
        renderCartPage();
      });
    });
  }

  // Clear cart button
  if (clearCartBtn) {
    clearCartBtn.addEventListener('click', () => {
      cart = [];
      localStorage.removeItem('cart');
      renderCartPage();
    });
  }

  // Initial render
  renderCartPage();
});
