const PRODUCTS={"vorratsdosen": {"name": "Luftdichte Vorratsdosen mit Bambusdeckel – 6er-Set", "price": 24.99, "img": "vorratsdosen.jpg"}, "schneidebrett": {"name": "Bambus Schneidebrett-Set – 3 Größen", "price": 19.99, "img": "schneidebrett.jpg"}, "aufbewahrungsboxen": {"name": "Faltbare Aufbewahrungsboxen mit Deckel – 4er-Set", "price": 29.99, "img": "aufbewahrungsboxen.jpg"}, "trinkflasche": {"name": "Edelstahl Trinkflasche 750 ml – Salbeigrün", "price": 16.99, "img": "trinkflasche.jpg"}, "reinigungstuecher": {"name": "Mikrofaser Reinigungstücher – 12er-Pack", "price": 12.99, "img": "reinigungstuecher.jpg"}, "einkaufstaschen": {"name": "Baumwoll-Einkaufstaschen – 3er-Set", "price": 14.99, "img": "einkaufstaschen.jpg"}, "backmatte": {"name": "Silikon-Backmatten – 2er-Set", "price": 13.99, "img": "backmatte.jpg"}, "kleiderbuegel": {"name": "Samt-Kleiderbügel platzsparend – 20er-Set", "price": 17.99, "img": "kleiderbuegel.jpg"}};
function getCart(){try{return JSON.parse(localStorage.getItem('nx_cart')||'{}')}catch(e){return{}}}
function saveCart(c){localStorage.setItem('nx_cart',JSON.stringify(c));updateCount();renderCart();}
function eur(v){return v.toFixed(2).replace('.',',')+' €';}
function addToCart(slug,qty){qty=qty||1;const c=getCart();c[slug]=(c[slug]||0)+qty;saveCart(c);toast('Zum Warenkorb hinzugefügt ✓');openCart();}
function setQty(slug,q){const c=getCart();if(q<=0)delete c[slug];else c[slug]=q;saveCart(c);if(document.getElementById('coItems'))renderCheckout();}
function cartSum(){const c=getCart();return Object.keys(c).reduce((s,k)=>s+PRODUCTS[k].price*c[k],0);}
function updateCount(){const c=getCart();const n=Object.values(c).reduce((a,b)=>a+b,0);const el=document.getElementById('cartCount');if(el)el.textContent=n;}
function renderCart(){const c=getCart();const box=document.getElementById('cartItems');if(!box)return;
const keys=Object.keys(c);
box.innerHTML=keys.length?keys.map(k=>'<div class="citem"><img src="'+ROOT+'images/'+PRODUCTS[k].img+'"><div><b>'+PRODUCTS[k].name+'</b><div class="qty"><button onclick="setQty(\''+k+'\','+(c[k]-1)+')">−</button><span>'+c[k]+'</span><button onclick="setQty(\''+k+'\','+(c[k]+1)+')">+</button></div></div><b>'+eur(PRODUCTS[k].price*c[k])+'</b></div>').join(''):'<p class="small" style="padding:16px">Ihr Warenkorb ist leer.</p>';
document.getElementById('cartTotal').textContent=eur(cartSum());}
function openCart(){renderCart();document.getElementById('cartDrawer').classList.add('open');document.getElementById('overlay').style.display='block';}
function closeCart(){document.getElementById('cartDrawer').classList.remove('open');document.getElementById('overlay').style.display='none';}
function toast(m){const t=document.getElementById('toast');t.textContent=m;t.classList.add('show');setTimeout(()=>t.classList.remove('show'),2200);}
function renderCheckout(){const c=getCart();const keys=Object.keys(c);const box=document.getElementById('coItems');if(!box)return;
box.innerHTML=keys.length?keys.map(k=>'<div class="row"><span>'+c[k]+' × '+PRODUCTS[k].name+'</span><b>'+eur(PRODUCTS[k].price*c[k])+'</b></div>').join(''):'<p>Ihr Warenkorb ist leer.</p>';
const sub=cartSum();const ship=sub===0?0:(sub>=49?0:4.99);
document.getElementById('coSub').textContent=eur(sub);
document.getElementById('coShip').textContent=ship===0?'Kostenlos':eur(ship);
document.getElementById('coTotal').textContent=eur(sub+ship);}
document.addEventListener('DOMContentLoaded',()=>{updateCount();renderCart();});
