
document.querySelectorAll('.add').forEach(btn=>{
  btn.addEventListener('click', async ()=>{
    const id = btn.dataset.id;
    await fetch('/products/api/add_to_cart', {
      method:'POST',
      headers:{'Content-Type':'application/json'},
      body: JSON.stringify({product_id: id, qty:1})
    });
    alert('Adicionado ao carrinho');
  });
});
