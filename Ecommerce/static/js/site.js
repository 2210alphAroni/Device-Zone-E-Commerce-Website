document.addEventListener('DOMContentLoaded', () => {
  const cartIcon = document.getElementById('cart-icon');
  const cartPopup = document.getElementById('cart-popup');
  const closePopup = document.getElementById('close-popup');
  const cartItemsContainer = document.getElementById('cart-items');
  const cartSummary = document.getElementById('cart-summary');

  // Load cart from localStorage
  let cart = JSON.parse(localStorage.getItem('cart')) || [];

  // --------------------------
  // Add to Cart buttons
  // --------------------------
  document.querySelectorAll('.add-to-cart').forEach(btn => {
    btn.addEventListener('click', () => {
      const card = btn.closest('.product-card');
      if (!card) return;

      const id = card.dataset.id;
      const name = card.querySelector('.phone-name').innerText.trim();
      const priceEl = card.querySelector('.price');
      const price = priceEl ? parseFloat(priceEl.dataset.price || priceEl.innerText.replace(/[^\d.]/g, '')) : 0;

      // Optional fields
      const titleEl = card.querySelector('.title');
      const sizeEl = card.querySelector('.size');
      const optionEl = card.querySelector('.option');

      const title = titleEl ? titleEl.innerText.trim() : '';
      const size = sizeEl ? sizeEl.innerText.trim() : '';
      const option = optionEl ? optionEl.innerText.trim() : '';

      // Check if product exists
      const existing = cart.find(item => item.id === id && item.title === title && item.size === size && item.option === option);
      if (existing) {
        existing.quantity += 1;
      } else {
        cart.push({ id, name, price, title, size, option, quantity: 1 });
      }

      // Save updated cart
      localStorage.setItem('cart', JSON.stringify(cart));

      renderCart();
      cartPopup.style.display = 'block';
    });
  });

  // --------------------------
  // Popup toggle
  // --------------------------
  cartIcon.addEventListener('click', () => {
    cartPopup.style.display = cartPopup.style.display === 'block' ? 'none' : 'block';
    renderCart();
  });

  closePopup.addEventListener('click', () => {
    cartPopup.style.display = 'none';
  });

  window.addEventListener('click', e => {
    if (!cartPopup.contains(e.target) && !cartIcon.contains(e.target)) {
      cartPopup.style.display = 'none';
    }
  });

  // --------------------------
  // Render popup cart
  // --------------------------
  function renderCart() {
    cartItemsContainer.innerHTML = '';
    cartSummary.innerHTML = '';

    if (cart.length === 0) {
      cartItemsContainer.innerHTML = 'Your cart is empty.';
      return;
    }

    let totalItems = 0;
    let totalPrice = 0;

    cart.forEach((item, index) => {
      totalItems += item.quantity;
      totalPrice += item.price * item.quantity;

      const div = document.createElement('div');
      div.classList.add('cart-item');
      div.innerHTML = `
        <p><strong>${item.name}</strong> - ৳${item.price}</p>
        <p>Title: ${item.title || '2025 series'} | Size: ${item.size || '6.8″ AMOLED'} | Option: ${item.option || 'Colors: Black / Gold / blue / Neavyblue / white'}</p>
        <div class="qty-controls">
          <button class="decrease" data-index="${index}">-</button>
          <span>${item.quantity}</span>
          <button class="increase" data-index="${index}">+</button>
          <button class="remove-item" data-index="${index}">Remove</button>
        </div>
      `;
      cartItemsContainer.appendChild(div);
    });

    cartSummary.innerHTML = `
      <p><strong>Total Items:</strong> ${totalItems}</p>
      <p><strong>Total:</strong> ৳${totalPrice}</p>
    `;

    localStorage.setItem('cart', JSON.stringify(cart));

    // Increase/decrease/remove functionality
    cartItemsContainer.querySelectorAll('.increase').forEach(btn => {
      btn.addEventListener('click', () => {
        cart[btn.dataset.index].quantity++;
        renderCart();
      });
    });

    cartItemsContainer.querySelectorAll('.decrease').forEach(btn => {
      btn.addEventListener('click', () => {
        const idx = btn.dataset.index;
        if (cart[idx].quantity > 1) cart[idx].quantity--;
        else cart.splice(idx, 1);
        renderCart();
      });
    });

    cartItemsContainer.querySelectorAll('.remove-item').forEach(btn => {
      btn.addEventListener('click', () => {
        cart.splice(btn.dataset.index, 1);
        renderCart();
      });
    });
  }

  // Initial render
  renderCart();

  // --------------------------
  // Checkout button
  // --------------------------
  const checkoutBtn = document.querySelector('.checkout-btn');
  if (checkoutBtn) {
    checkoutBtn.addEventListener('click', () => {
      window.location.href = '/cart/';
    });
  }
});
