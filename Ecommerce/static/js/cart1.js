document.addEventListener('DOMContentLoaded', () => {
  // Load or initialize cart
  let cart = JSON.parse(localStorage.getItem('cart')) || [];

  // Add to Cart buttons (on any page)
  const addToCartButtons = document.querySelectorAll('.add-to-cart');

  addToCartButtons.forEach(button => {
    button.addEventListener('click', () => {
      const id = button.dataset.id;
      const name = button.dataset.name;
      const price = parseFloat(button.dataset.price);

      // Check if item already exists in cart
      const existingItem = cart.find(item => item.id === id);

      if (existingItem) {
        existingItem.quantity += 1;
      } else {
        cart.push({
          id: id,
          name: name,
          price: price,
          quantity: 1
        });
      }

      // Save back to localStorage
      localStorage.setItem('cart', JSON.stringify(cart));

      // Optional feedback
      alert(`${name} added to cart!`);
    });
  });
});
