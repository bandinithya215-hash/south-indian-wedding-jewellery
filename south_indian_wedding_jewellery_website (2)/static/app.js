let products = [];
let wishlist = [];
const toastEl = document.getElementById('toast');
function toast(message){toastEl.textContent=message;toastEl.classList.add('show');setTimeout(()=>toastEl.classList.remove('show'),2200)}
async function loadWishlist(){
  const r=await fetch('/api/wishlist'); wishlist=await r.json();
  document.getElementById('wish-count').textContent=wishlist.length;
  document.querySelectorAll('.heart').forEach(b=>{const id=b.getAttribute('onclick').match(/'([^']+)'/)[1];b.classList.toggle('saved',wishlist.includes(id));b.textContent=wishlist.includes(id)?'♥':'♡'});
}
async function toggleWishlist(id){
  if(wishlist.includes(id)){await fetch('/api/wishlist/'+id,{method:'DELETE'});toast('Removed from wishlist');}
  else{await fetch('/api/wishlist',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({product_id:id})});toast('Added to wishlist');}
  await loadWishlist(); if(document.getElementById('drawer').classList.contains('open')) await showWishlist();
}
function addToBag(id){toast('Demo: shopping bag feature can be connected next.')}
async function showWishlist(){
  const r=await fetch('/api/products');products=await r.json();await loadWishlist();
  const area=document.getElementById('wishlist-items');
  const selected=products.filter(p=>wishlist.includes(p.id));
  area.innerHTML=selected.length?selected.map(p=>`<div class="wish-item"><img src="${p.image}" alt=""><div><h3>${p.name}</h3><p>₹${p.price.toLocaleString('en-IN')}</p><button onclick="toggleWishlist('${p.id}')">Remove</button></div></div>`).join(''):'<p>Your wishlist is waiting for something beautiful.</p>';
  document.getElementById('drawer').classList.add('open');document.getElementById('backdrop').classList.add('open');
}
function closeWishlist(){document.getElementById('drawer').classList.remove('open');document.getElementById('backdrop').classList.remove('open')}
document.querySelectorAll('.filter').forEach(btn=>btn.addEventListener('click',()=>{
  document.querySelectorAll('.filter').forEach(b=>b.classList.remove('active'));btn.classList.add('active');
  document.querySelectorAll('.product-card').forEach(card=>card.style.display=btn.dataset.category==='All'||card.dataset.category===btn.dataset.category?'':'none');
}));
loadWishlist();
