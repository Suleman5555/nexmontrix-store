const PRODUCTS={"vorratsdosen": {"name": "Airtight Glass Storage Jars with Bamboo Lids – Set of 6", "price": 24.99, "img": "vorratsdosen.jpg"}, "schneidebrett": {"name": "Bamboo Cutting Board Set – 3 Sizes", "price": 19.99, "img": "schneidebrett.jpg"}, "aufbewahrungsboxen": {"name": "Foldable Storage Boxes with Lids – Set of 4", "price": 29.99, "img": "aufbewahrungsboxen.jpg"}, "trinkflasche": {"name": "Stainless Steel Water Bottle 750 ml – Sage Green", "price": 16.99, "img": "trinkflasche.jpg"}, "reinigungstuecher": {"name": "Microfiber Cleaning Cloths – Pack of 12", "price": 12.99, "img": "reinigungstuecher.jpg"}, "einkaufstaschen": {"name": "Cotton Shopping Tote Bags – Set of 3", "price": 14.99, "img": "einkaufstaschen.jpg"}, "backmatte": {"name": "Silicone Baking Mats – Set of 2", "price": 13.99, "img": "backmatte.jpg"}, "kleiderbuegel": {"name": "Space-Saving Velvet Hangers – Set of 20", "price": 17.99, "img": "kleiderbuegel.jpg"}, "dinnerware": {"name": "Ceramic Stoneware Dinner Set – 12 Pieces", "price": 49.99, "img": "dinnerware.jpg"}, "towels": {"name": "Luxury Cotton Towel Set – 6 Pieces", "price": 34.99, "img": "towels.jpg"}, "desk-organizer": {"name": "Bamboo Desk Organizer with Drawer", "price": 22.99, "img": "desk-organizer.jpg"}, "lunch-bag": {"name": "Insulated Lunch Bag – Leak-Proof, 10 L", "price": 18.99, "img": "lunch-bag.jpg"}};
function getCart(){try{return JSON.parse(localStorage.getItem('nx_cart')||'{}')}catch(e){return{}}}
function saveCart(c){localStorage.setItem('nx_cart',JSON.stringify(c));updateCount();renderCart();}
function eur(v){return '€'+v.toFixed(2);}
function addToCart(slug,qty){qty=qty||1;const c=getCart();c[slug]=(c[slug]||0)+qty;saveCart(c);toast('Added to cart ✓');openCart();}
function setQty(slug,q){const c=getCart();if(q<=0)delete c[slug];else c[slug]=q;saveCart(c);if(document.getElementById('coItems'))renderCheckout();}
function cartSum(){const c=getCart();return Object.keys(c).reduce((s,k)=>s+PRODUCTS[k].price*c[k],0);}
function updateCount(){const c=getCart();const n=Object.values(c).reduce((a,b)=>a+b,0);const el=document.getElementById('cartCount');if(el)el.textContent=n;}
function renderCart(){const c=getCart();const box=document.getElementById('cartItems');if(!box)return;
const keys=Object.keys(c);
box.innerHTML=keys.length?keys.map(k=>'<div class="citem"><img src="'+ROOT+'images/'+PRODUCTS[k].img+'"><div><b>'+PRODUCTS[k].name+'</b><div class="qty"><button onclick="setQty(\''+k+'\','+(c[k]-1)+')">−</button><span>'+c[k]+'</span><button onclick="setQty(\''+k+'\','+(c[k]+1)+')">+</button></div></div><b>'+eur(PRODUCTS[k].price*c[k])+'</b></div>').join(''):'<p class="small" style="padding:16px">Your Cart ist leer.</p>';
document.getElementById('cartTotal').textContent=eur(cartSum());}
function openCart(){renderCart();document.getElementById('cartDrawer').classList.add('open');document.getElementById('overlay').style.display='block';}
function closeCart(){document.getElementById('cartDrawer').classList.remove('open');document.getElementById('overlay').style.display='none';}
function toast(m){const t=document.getElementById('toast');t.textContent=m;t.classList.add('show');setTimeout(()=>t.classList.remove('show'),2200);}
function renderCheckout(){const c=getCart();const keys=Object.keys(c);const box=document.getElementById('coItems');if(!box)return;
box.innerHTML=keys.length?keys.map(k=>'<div class="row"><span>'+c[k]+' × '+PRODUCTS[k].name+'</span><b>'+eur(PRODUCTS[k].price*c[k])+'</b></div>').join(''):'<p>Your Cart ist leer.</p>';
const sub=cartSum();const ship=sub===0?0:(sub>=49?0:4.99);
document.getElementById('coSub').textContent=eur(sub);
document.getElementById('coShip').textContent=ship===0?'Free':eur(ship);
document.getElementById('coTotal').textContent=eur(sub+ship);}
document.addEventListener('DOMContentLoaded',()=>{updateCount();renderCart();});
