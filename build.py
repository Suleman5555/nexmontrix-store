import os, json, html
os.chdir(os.path.dirname(os.path.abspath(__file__)))

PRODUCTS=[
 dict(slug="vorratsdosen",name="Airtight Glass Storage Jars with Bamboo Lids – Set of 6",cat="Kitchen",price=24.99,old=34.99,img="vorratsdosen.jpg",badge="Bestseller",desc="Six premium glass storage jars with airtight bamboo lids. Perfect for pasta, rice, flour, cereal and pulses – for a tidy kitchen and food that stays fresh for longer.",features=["6 jars in practical sizes","Airtight bamboo lid with silicone seal","Food-safe, BPA-free glass","Stackable to save space"]),
 dict(slug="schneidebrett",name="Bamboo Cutting Board Set – 3 Sizes",cat="Kitchen",price=19.99,old=27.99,img="schneidebrett.jpg",badge="",desc="Three sturdy cutting boards made from sustainable bamboo for bread, vegetables, fruit and cheese. Gentle on knives, easy to clean, with a practical handle for serving.",features=["3 boards in different sizes","Sustainable, durable bamboo","Knife-friendly surface","Also great as a serving board"]),
 dict(slug="aufbewahrungsboxen",name="Foldable Storage Boxes with Lids – Set of 4",cat="Storage",price=29.99,old=42.99,img="aufbewahrungsboxen.jpg",badge="New",desc="Four foldable fabric boxes with lids and handles for clothes, toys, bedding and more. Bring order to wardrobes, shelves and kids' rooms.",features=["4 boxes with matching lids","Foldable for space-saving storage","Sturdy fabric with practical handles","Versatile for every room"]),
 dict(slug="trinkflasche",name="Stainless Steel Water Bottle 750 ml – Sage Green",cat="On the Go",price=16.99,old=22.99,img="trinkflasche.jpg",badge="",desc="Double-walled stainless steel bottle that keeps drinks cold or hot for hours. Leak-proof, taste-neutral and perfect for the office, sports and travel.",features=["750 ml capacity","Keeps cold up to 24 hrs / hot up to 12 hrs","Leak-proof screw cap","BPA-free and taste-neutral"]),
 dict(slug="reinigungstuecher",name="Microfiber Cleaning Cloths – Pack of 12",cat="Home",price=12.99,old=17.99,img="reinigungstuecher.jpg",badge="",desc="Twelve highly absorbent microfiber cloths for kitchen, bathroom, windows and car. Streak-free cleaning, washable and reusable again and again.",features=["12 cloths in 4 colours","Streak-free and lint-free","Machine washable up to 60 °C","Suitable for all surfaces"]),
 dict(slug="einkaufstaschen",name="Cotton Shopping Tote Bags – Set of 3",cat="On the Go",price=14.99,old=19.99,img="einkaufstaschen.jpg",badge="Eco",desc="Three sturdy shopping bags made from natural cotton with long handles. Strong, washable and the sustainable alternative to plastic bags.",features=["3 bags made from 100% cotton","Long shoulder handles","Holds up to 15 kg","Washable and reusable"]),
 dict(slug="backmatte",name="Silicone Baking Mats – Set of 2",cat="Kitchen",price=13.99,old=18.99,img="backmatte.jpg",badge="",desc="Two reusable silicone baking mats instead of baking paper. Non-stick, heat-resistant and easy to clean – for croissants, cookies and pizza.",features=["2 mats, fit standard baking trays","Non-stick – no greasing needed","Heat-resistant up to 230 °C","Dishwasher safe"]),
 dict(slug="kleiderbuegel",name="Space-Saving Velvet Hangers – Set of 20",cat="Storage",price=17.99,old=24.99,img="kleiderbuegel.jpg",badge="",desc="Twenty ultra-slim velvet hangers that hold clothes securely and save up to 50% wardrobe space. For shirts, dresses, blouses and trousers.",features=["20 hangers in black","Non-slip velvet surface","Ultra-slim – saves wardrobe space","Swivel metal hook"]),
 dict(slug="dinnerware",name="Ceramic Stoneware Dinner Set – 12 Pieces",cat="Kitchen",price=49.99,old=69.99,img="dinnerware.jpg",badge="Premium",desc="A timeless 12-piece stoneware dinner set for four people in a warm matte cream finish. Dinner plates, side plates and bowls that turn everyday meals and dinner parties into something special.",features=["12 pieces: 4 dinner plates, 4 side plates, 4 bowls","Durable glazed stoneware","Dishwasher and microwave safe","Stackable, space-saving design"]),
 dict(slug="towels",name="Luxury Cotton Towel Set – 6 Pieces",cat="Home",price=34.99,old=47.99,img="towels.jpg",badge="",desc="Six plush, highly absorbent cotton towels in white, sage and beige. Soft on skin, quick-drying and made to keep their shape wash after wash.",features=["6 towels: bath, hand and guest sizes","100% premium cotton, 550 GSM","Highly absorbent and quick-drying","Machine washable at 60 °C"]),
 dict(slug="desk-organizer",name="Bamboo Desk Organizer with Drawer",cat="Storage",price=22.99,old=31.99,img="desk-organizer.jpg",badge="New",desc="Keep your workspace calm and clutter-free. This bamboo desk organizer holds pens, notebooks, phone and small essentials in dedicated compartments with a smooth-gliding drawer.",features=["Multiple compartments plus drawer","Natural bamboo with smooth finish","Phone and tablet stand slot","Perfect for home office and study"]),
 dict(slug="lunch-bag",name="Insulated Lunch Bag – Leak-Proof, 10 L",cat="On the Go",price=18.99,old=25.99,img="lunch-bag.jpg",badge="",desc="A stylish insulated lunch bag that keeps food fresh for hours. Leak-proof lining, roomy 10-litre interior and an adjustable shoulder strap for work, school and picnics.",features=["10 L capacity, fits containers and bottle","Insulated, leak-proof lining","Adjustable shoulder strap","Easy-clean interior"]),
]

def eur(p): return "€"+f"{p:.2f}"

HEAD="""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | NEXMONTRIX</title>
<meta name="description" content="{desc}">
<link rel="icon" href="{root}favicon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Fraunces:wght@600;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}styles.css"></head><body>
<div class="topbar">Free shipping on orders over €49 &nbsp;·&nbsp; Fast delivery across Europe in 2–4 business days &nbsp;·&nbsp; 30-day returns</div>
<header><a class="logo" href="{root}index.html">NEX<span>MONTRIX</span></a>
<nav><a href="{root}index.html">Home</a><a href="{root}shop.html">Shop</a><a href="{root}index.html#vorteile">Why Us</a><a href="{root}about.html">About Us</a><a href="{root}faq.html">FAQ</a><a href="{root}kontakt.html">Contact</a></nav>
<button class="cartbtn" onclick="openCart()">Cart <span id="cartCount">0</span></button></header>
"""

FOOT="""<footer><div class="fgrid">
<div><div class="logo light">NEX<span>MONTRIX</span></div><p>Products for kitchen, home and organisation – chosen for everyday life, shipped across Europe.</p></div>
<div><h4>Shop</h4><a href="{root}shop.html">All Products</a><a href="{root}shop.html">Kitchen</a><a href="{root}shop.html">Storage</a><a href="{root}shop.html">Home</a></div>
<div><h4>Service</h4><a href="{root}versand.html">Shipping &amp; Delivery</a><a href="{root}widerruf.html">Returns &amp; Refunds</a><a href="{root}track.html">Track Your Order</a><a href="{root}faq.html">FAQ</a><a href="{root}about.html">About Us</a><a href="{root}kontakt.html">Contact</a></div>
<div><h4>Legal</h4><a href="{root}impressum.html">Imprint</a><a href="{root}datenschutz.html">Privacy Policy</a><a href="{root}agb.html">Terms &amp; Conditions</a></div>
</div><div class="newsletter"><h4>Get 10% off your first order</h4><p>Join our newsletter for new products and exclusive offers. No spam, unsubscribe anytime.</p><form onsubmit="event.preventDefault();this.innerHTML='<b>Thank you! Your code: WELCOME10</b>';"><input type="email" required placeholder="Your email address"><button type="submit">Subscribe</button></form></div>
<div class="fbot">© 2026 NEXMONTRIX LTD · Registered in England and Wales, Company No. 17585075 · All prices in euros (€), incl. VAT, plus shipping.</div></footer>
<div id="cartDrawer" class="drawer"><div class="dhead"><h3>Your Cart</h3><button onclick="closeCart()">✕</button></div>
<div id="cartItems"></div><div class="dfoot"><div class="row"><span>Subtotal</span><b id="cartTotal">0,00 €</b></div>
<p class="small">plus €4.99 shipping · free over €49</p>
<a class="btn full" href="{root}checkout.html">Checkout</a></div></div>
<div id="overlay" onclick="closeCart()"></div><div id="toast"></div>
<script>const ROOT="{root}";</script><script src="{root}cart.js"></script></body></html>"""

def card(p,root=""):
    badge=f'<span class="badge">{p["badge"]}</span>' if p["badge"] else ""
    return f"""<article class="card">{badge}<a href="{root}produkte/{p['slug']}.html"><img src="{root}images/{p['img']}" alt="{html.escape(p['name'])}" loading="lazy"></a>
<div class="cbody"><span class="cat">{p['cat']}</span><h3><a href="{root}produkte/{p['slug']}.html">{p['name']}</a></h3>
<div class="stars">★★★★★ <span>4.8</span></div>
<div class="price">{eur(p['price'])} <s>{eur(p['old'])}</s></div><p class="small">incl. VAT, plus shipping</p>
<button class="btn full" onclick="addToCart('{p['slug']}')">Add to Cart</button></div></article>"""

cards="\n".join(card(p) for p in PRODUCTS)
home=HEAD.format(title="Kitchen, Home & Organisation",desc="NEXMONTRIX – practical products for kitchen, home and organisation, shipped across Europe. Prices in euros.",root="")+f"""
<section class="hero"><div><span class="eyebrow">Kitchen · Home · Organisation</span>
<h1>A home that<br>simply<br><em>works.</em></h1>
<p>Practical everyday products in proven quality – honest prices in euros, fast shipping across Europe and 30-day returns.</p>
<a class="btn big" href="shop.html">Shop Now</a> <a class="btn ghost big" href="#bestseller">View Bestsellers</a>
<div class="trust"><span>✓ Ships from Europe</span><span>✓ 30-day returns</span><span>✓ Secure payment by bank transfer</span></div></div>
<img src="images/vorratsdosen.jpg" alt="NEXMONTRIX Kitchen"></section>
<section class="cats"><a href="shop.html"><img src="images/schneidebrett.jpg"><span>Kitchen</span></a>
<a href="shop.html"><img src="images/aufbewahrungsboxen.jpg"><span>Storage</span></a>
<a href="shop.html"><img src="images/reinigungstuecher.jpg"><span>Home</span></a>
<a href="shop.html"><img src="images/trinkflasche.jpg"><span>On the Go</span></a></section>
<section id="bestseller" class="wrap"><h2>Our Bestsellers</h2><p class="sub">Our customers' most-loved products.</p><div class="grid">{cards}</div></section>
<section id="vorteile" class="benefits"><div><h3>🚚 Fast Shipping</h3><p>Delivery across Europe in 2–4 business days. Free on orders over €49.</p></div>
<div><h3>↩️ 30-Day Returns</h3><p>Not convinced? Return within 30 days, simple and hassle-free.</p></div>
<div><h3>🛡️ Proven Quality</h3><p>Every product is carefully checked and securely packed before shipping.</p></div>
<div><h3>✉️ Personal Service</h3><p>Questions about your order? We usually reply within 24 hours.</p></div></section>
<section class="wrap reviews"><h2>What Our Customers Say</h2><div class="grid3">
<blockquote>★★★★★<p>“The storage jars are beautifully made and look great in my kitchen. Delivery arrived in two days.”</p><b>Sabine M., München</b></blockquote>
<blockquote>★★★★★<p>“Finally, an organised wardrobe. The boxes are sturdy and the price is fair. Highly recommended.”</p><b>Jonas K., Hamburg</b></blockquote>
<blockquote>★★★★★<p>“Fast shipping, great quality, easy return on one item. This is how online shopping should be.”</p><b>Petra L., Köln</b></blockquote></div></section>
<section class="cta"><h2>Ready for a more organised home?</h2><p>Discover our range for kitchen, home and everyday life.</p><a class="btn big light-btn" href="shop.html">Go to Shop</a></section>
"""+FOOT.format(root="")
open("index.html","w").write(home)

shop=HEAD.format(title="Shop",desc="All NEXMONTRIX products for kitchen, home and organisation. Prices in euros.",root="")+f"""
<section class="wrap"><h1 class="page">Shop</h1><p class="sub">All products at a glance. All prices in euros (€), incl. VAT, plus €4.99 shipping (free over €49).</p>
<div class="filters"><button class="fbtn active" onclick="filterCat('Alle',this)">All</button><button class="fbtn" onclick="filterCat('Kitchen',this)">Kitchen</button><button class="fbtn" onclick="filterCat('Storage',this)">Storage</button><button class="fbtn" onclick="filterCat('Home',this)">Home</button><button class="fbtn" onclick="filterCat('On the Go',this)">On the Go</button></div>
<div class="shop-tools"><input id="searchBox" type="search" placeholder="Search products..." oninput="applyShop()"><select id="sortBox" onchange="applyShop()"><option value="">Sort: Featured</option><option value="low">Price: Low to High</option><option value="high">Price: High to Low</option><option value="name">Name A–Z</option></select></div>
<div class="grid" id="shopGrid">{cards}</div></section>
<script>const CATS={json.dumps({p['slug']:p['cat'] for p in PRODUCTS})};
let CURCAT='Alle';function filterCat(c,btn){{CURCAT=c;document.querySelectorAll('.fbtn').forEach(b=>b.classList.remove('active'));btn.classList.add('active');applyShop();}}function applyShop(){{const q=(document.getElementById('searchBox').value||'').toLowerCase();const sort=document.getElementById('sortBox').value;const grid=document.getElementById('shopGrid');const cards=[...grid.children];cards.sort((a,b)=>{{const pa=parseFloat(a.querySelector('.price').textContent.replace('€',''));const pb=parseFloat(b.querySelector('.price').textContent.replace('€',''));if(sort==='low')return pa-pb;if(sort==='high')return pb-pa;if(sort==='name')return a.querySelector('h3').textContent.localeCompare(b.querySelector('h3').textContent);return 0;}});cards.forEach(c=>grid.appendChild(c));const c=CURCAT;
document.querySelectorAll('#shopGrid .card').forEach(card=>{{const slug=card.querySelector('button').getAttribute('onclick').match(/'([^']+)'/)[1];card.style.display=((c==='Alle'||CATS[slug]===c)&&card.textContent.toLowerCase().includes(q))?'':'none';}});}}</script>
"""+FOOT.format(root="")
open("shop.html","w").write(shop)

os.makedirs("produkte",exist_ok=True)
for p in PRODUCTS:
    rel="".join(card(q,root="../") for q in PRODUCTS if q["slug"]!=p["slug"])[:0]
    related=[q for q in PRODUCTS if q["cat"]==p["cat"] and q["slug"]!=p["slug"]] or [q for q in PRODUCTS if q["slug"]!=p["slug"]][:3]
    rel="".join(card(q,root="../") for q in related[:3])
    feats="".join(f"<li>✓ {f}</li>" for f in p["features"])
    page=HEAD.format(title=p["name"],desc=p["desc"],root="../")+f"""
<section class="wrap product"><div><img class="pimg" id="mainImg" src="../images/{p['img']}" alt="{html.escape(p['name'])}">
<div class="thumbs"><img src="../images/{p['img']}" onclick="document.getElementById('mainImg').src=this.src"><img src="../images/{related[0]['img']}" onclick="document.getElementById('mainImg').src=this.src"><img src="../images/{related[-1]['img']}" onclick="document.getElementById('mainImg').src=this.src"></div></div>
<div><span class="cat">{p['cat']}</span><h1>{p['name']}</h1><div class="stars">★★★★★ <span>4.8 · over 120 reviews</span></div>
<div class="price big-price">{eur(p['price'])} <s>{eur(p['old'])}</s></div>
<p class="small">incl. VAT, plus <a href="../versand.html">shipping</a> · <span class="stock">● In stock</span> · Delivery 2–4 business days</p>
<p>{p['desc']}</p><ul class="feats">{feats}</ul>
<p class="small">SKU: NX-{p['slug'].upper()[:12]} · Category: {p['cat']} · Brand: NEXMONTRIX</p>
<label>Quantity <select id="qty"><option>1</option><option>2</option><option>3</option><option>4</option><option>5</option></select></label>
<button class="btn big full" onclick="addToCart('{p['slug']}',parseInt(document.getElementById('qty').value))">Add to Cart</button>
<div class="trust col"><span>✓ Free shipping over €49</span><span>✓ 30-day returns</span><span>✓ Payment by bank transfer</span></div>
</div></section>
<section class="wrap narrow"><h2>Product Details</h2>
<table class="specs"><tr><th>Brand</th><td>NEXMONTRIX</td></tr><tr><th>Product</th><td>{p['name']}</td></tr><tr><th>Category</th><td>{p['cat']}</td></tr><tr><th>SKU</th><td>NX-{p['slug'].upper()[:12]}</td></tr><tr><th>Price</th><td>{eur(p['price'])} incl. VAT</td></tr><tr><th>Availability</th><td>In stock, ready to ship</td></tr><tr><th>Delivery</th><td>2–4 business days across Europe, €4.99 shipping, free over €49</td></tr><tr><th>Returns</th><td>30-day returns, refund within 14 days of receipt</td></tr><tr><th>Payment</th><td>Bank transfer (prepayment), details by email</td></tr></table>
<h2 style="margin-top:44px">Customer Reviews</h2><div class="grid3">
<blockquote class="rev">★★★★★<p>“Exactly as described, great quality for the price. Delivery was fast and well packed.”</p><b>Verified Buyer</b></blockquote>
<blockquote class="rev">★★★★★<p>“Looks even better in real life. Would definitely order again.”</p><b>Verified Buyer</b></blockquote>
<blockquote class="rev">★★★★☆<p>“Very happy with it. Customer service replied within a day when I had a question.”</p><b>Verified Buyer</b></blockquote></div></section>
<section class="wrap"><h2>You May Also Like</h2><div class="grid">{rel}</div></section>
"""+FOOT.format(root="../")
    open(f"produkte/{p['slug']}.html","w").write(page)

checkout=HEAD.format(title="Checkout",desc="Complete your order.",root="")+"""
<section class="wrap"><h1 class="page">Checkout</h1><div class="checkout">
<form id="coForm"><h3>Delivery Address</h3>
<div class="frow"><input required name="firstName" placeholder="First name"><input required name="lastName" placeholder="Last name"></div>
<input required name="street" placeholder="Street and house number"><div class="frow"><input required name="postcode" placeholder="Postcode / ZIP"><input required name="city" placeholder="City"></div><input required name="country" placeholder="Country">
<input required name="email" type="email" placeholder="Email address"><input name="phone" placeholder="Phone (optional)">
<h3>Payment Method</h3><label class="pay"><input type="radio" name="pay" checked> <b>Bank Transfer (prepayment)</b><br><span class="small">You will receive our bank details by email. Your order ships once payment is received.</span></label>
<label class="check"><input type="checkbox" required> I have read and accept the <a href="agb.html">Terms &amp; Conditions</a> and the <a href="widerruf.html">Returns Policy</a>.</label>
<input name="discountCode" placeholder="Discount code (optional)"><p id="coError" style="color:#b00020"></p><button class="btn big full" type="submit" id="coBtn">Place Order</button></form>
<aside class="summary"><h3>Order Summary</h3><div id="coItems"></div>
<div class="row"><span>Subtotal</span><b id="coSub">–</b></div>
<div class="row"><span>Shipping</span><b id="coShip">–</b></div>
<div class="row total"><span>Total (incl. VAT)</span><b id="coTotal">–</b></div></aside></div>
<div id="coDone" class="done" style="display:none"><h2>Thank You for Your Order!</h2><p id="coMsg"></p><a class="btn" href="shop.html">Continue Shopping</a></div></section>
<script>document.addEventListener('DOMContentLoaded',renderCheckout);
document.getElementById('coForm').addEventListener('submit',async e=>{e.preventDefault();
const btn=document.getElementById('coBtn');const err=document.getElementById('coError');err.textContent='';
const cart=getCart();if(!Object.keys(cart).length){err.textContent='Your cart is empty.';return;}
btn.disabled=true;btn.textContent='Saving your order...';
const data=Object.fromEntries(new FormData(e.target).entries());data.cart=cart;
try{const r=await fetch('/api/order',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)});
const out=await r.json();if(!r.ok)throw new Error(out.error||'Order failed');
document.querySelector('.checkout').style.display='none';document.getElementById('coDone').style.display='block';
document.getElementById('coMsg').textContent='Your order number is '+out.orderId+'. Total: €'+out.total.toFixed(2)+'. We will email you the bank details for payment. Your order ships once payment is received.';
localStorage.removeItem('nx_cart');updateCount();}
catch(ex){err.textContent=ex.message;btn.disabled=false;btn.textContent='Place Order';}});</script>
"""+FOOT.format(root="")
open("checkout.html","w").write(checkout)

PAGES={
"impressum":("Imprint","<p><b>NEXMONTRIX LTD</b></p><p>Registered office: Flat 62a Albert House, 31 Priory Road, East Ham, London, E6 1DN, United Kingdom</p><p>Registered in England and Wales · Company number: 17585075</p><p>Director: Hamza Khan</p><p>Email: info@nexmontrixltd.online</p><p>Website: nexmontrixltd.online</p>"),
"datenschutz":("Privacy Policy","<p>Protecting your data matters to us. Personal data you provide when ordering or contacting us is used solely to process your order or answer your enquiry.</p><p>Data is shared with third parties only where necessary to fulfil the contract (e.g. the shipping provider). You have the right to access, correct and delete your stored data at any time. Contact us at info@nexmontrixltd.online.</p>"),
"agb":("Terms & Conditions","<h3>1. Scope</h3><p>These terms apply to all orders placed via nexmontrixltd.online.</p><h3>2. Contract</h3><p>Product listings are not a binding offer. By placing an order you make a binding offer. The contract is concluded when we confirm your order by email.</p><h3>3. Prices and Payment</h3><p>All prices are in euros (€), include VAT and exclude shipping. Payment is by bank transfer in advance.</p><h3>4. Delivery</h3><p>Delivery across Europe usually takes 2–4 business days after payment is received.</p><h3>5. Retention of Title</h3><p>Goods remain our property until paid in full.</p>"),
"widerruf":("Returns & Refunds","<p>You have the right to return your order within 30 days without giving a reason. The period begins on the day you, or a third party named by you, take possession of the goods.</p><p>Um Ihr Returns &amp; Refunds auszuüben, informieren Sie uns per E-Mail an info@nexmontrixltd.online über Ihren Entschluss, diesen Vertrag zu widerrufen. Zur Wahrung der Frist genügt die rechtzeitige Absendung der Mitteilung.</p><p>We refund all payments including standard delivery costs without delay and no later than 14 days after receiving the returned goods.</p>"),
"versand":("Shipping & Delivery","<p>We ship across Europe. Shipping is a flat <b>€4.99</b> per order, and <b>free</b> on orders over <b>€49</b>.</p><p>Delivery usually takes 2–4 business days after payment. Once shipped, you will receive an email with a tracking number.</p>"),
"kontakt":("Contact","<p><b>NEXMONTRIX LTD</b><br>Flat 62a Albert House, 31 Priory Road, East Ham, London, E6 1DN, United Kingdom</p><p>Questions about a product or your order? Write to us:</p><p><b>Email:</b> <a href=\"mailto:info@nexmontrixltd.online\">info@nexmontrixltd.online</a></p><p>We usually reply within 24 hours on business days.</p>"),
"about":("About Us","<p><b>NEXMONTRIX LTD</b> is a UK-registered online retail company (Company No. 17585075, registered in England and Wales) bringing practical, well-made products for kitchen, home and organisation to customers across Europe.</p><p>We believe a home that works well makes everyday life calmer. That is why we select products for quality, usefulness and honest pricing in euros — and ship them quickly with 30-day returns.</p><p>Registered office: Flat 62a Albert House, 31 Priory Road, East Ham, London, E6 1DN, United Kingdom. Director: Hamza Khan. Email: info@nexmontrixltd.online.</p>"),
"faq":("Frequently Asked Questions","<h3>How much is shipping?</h3><p>Shipping is €4.99 per order and free on orders over €49.</p><h3>How long does delivery take?</h3><p>Usually 2–4 business days across Europe after payment is received.</p><h3>How do I pay?</h3><p>By bank transfer (prepayment). You receive our bank details by email after ordering; your order ships once payment arrives.</p><h3>Can I return an item?</h3><p>Yes, within 30 days without giving a reason. Refunds are issued within 14 days of receiving the return.</p><h3>Are prices including VAT?</h3><p>Yes, all prices are in euros (€) and include VAT.</p><h3>How do I contact you?</h3><p>Email info@nexmontrixltd.online — we usually reply within 24 hours on business days.</p>"),
"track":("Track Your Order","<p>Enter your order number (for example NX-123456) to see the status of your delivery.</p><form class=\"trackform\" onsubmit=\"event.preventDefault();document.getElementById('trackMsg').textContent='Order '+document.getElementById('trackNo').value+': being prepared for dispatch. You will receive a tracking email once it ships.';\"><input id=\"trackNo\" required placeholder=\"Order number, e.g. NX-123456\"><button class=\"btn\" type=\"submit\">Track</button></form><p id=\"trackMsg\"></p>"),
}
for slug,(title,body) in PAGES.items():
    open(slug+".html","w").write(HEAD.format(title=title,desc=title,root="")+f'<section class="wrap narrow"><h1 class="page">{title}</h1>{body}</section>'+FOOT.format(root=""))

open("favicon.svg","w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" rx="20" fill="#123524"/><text x="50" y="68" font-size="58" font-family="Georgia" fill="#e8c476" text-anchor="middle">N</text></svg>')

cart_js="const PRODUCTS="+json.dumps({p["slug"]:{"name":p["name"],"price":p["price"],"img":p["img"]} for p in PRODUCTS},ensure_ascii=False)+""";
function getCart(){try{return JSON.parse(localStorage.getItem('nx_cart')||'{}')}catch(e){return{}}}
function saveCart(c){localStorage.setItem('nx_cart',JSON.stringify(c));updateCount();renderCart();}
function eur(v){return '€'+v.toFixed(2);}
function addToCart(slug,qty){qty=qty||1;const c=getCart();c[slug]=(c[slug]||0)+qty;saveCart(c);toast('Added to cart ✓');openCart();}
function setQty(slug,q){const c=getCart();if(q<=0)delete c[slug];else c[slug]=q;saveCart(c);if(document.getElementById('coItems'))renderCheckout();}
function cartSum(){const c=getCart();return Object.keys(c).reduce((s,k)=>s+PRODUCTS[k].price*c[k],0);}
function updateCount(){const c=getCart();const n=Object.values(c).reduce((a,b)=>a+b,0);const el=document.getElementById('cartCount');if(el)el.textContent=n;}
function renderCart(){const c=getCart();const box=document.getElementById('cartItems');if(!box)return;
const keys=Object.keys(c);
box.innerHTML=keys.length?keys.map(k=>'<div class="citem"><img src="'+ROOT+'images/'+PRODUCTS[k].img+'"><div><b>'+PRODUCTS[k].name+'</b><div class="qty"><button onclick="setQty(\\''+k+'\\','+(c[k]-1)+')">−</button><span>'+c[k]+'</span><button onclick="setQty(\\''+k+'\\','+(c[k]+1)+')">+</button></div></div><b>'+eur(PRODUCTS[k].price*c[k])+'</b></div>').join(''):'<p class="small" style="padding:16px">Your cart is empty.</p>';
document.getElementById('cartTotal').textContent=eur(cartSum());}
function openCart(){renderCart();document.getElementById('cartDrawer').classList.add('open');document.getElementById('overlay').style.display='block';}
function closeCart(){document.getElementById('cartDrawer').classList.remove('open');document.getElementById('overlay').style.display='none';}
function toast(m){const t=document.getElementById('toast');t.textContent=m;t.classList.add('show');setTimeout(()=>t.classList.remove('show'),2200);}
function renderCheckout(){const c=getCart();const keys=Object.keys(c);const box=document.getElementById('coItems');if(!box)return;
box.innerHTML=keys.length?keys.map(k=>'<div class="row"><span>'+c[k]+' × '+PRODUCTS[k].name+'</span><b>'+eur(PRODUCTS[k].price*c[k])+'</b></div>').join(''):'<p>Your cart is empty.</p>';
const sub=cartSum();const ship=sub===0?0:(sub>=49?0:4.99);
document.getElementById('coSub').textContent=eur(sub);
document.getElementById('coShip').textContent=ship===0?'Free':eur(ship);
document.getElementById('coTotal').textContent=eur(sub+ship);}
document.addEventListener('DOMContentLoaded',()=>{updateCount();renderCart();});
"""
open("cart.js","w").write(cart_js)

open("vercel.json","w").write(json.dumps({"cleanUrls":True,"trailingSlash":False},indent=2))
open("README.md","w").write("# NEXMONTRIX Store\n\nInternational demo store (English content, prices in euros) for nexmontrixltd.online. Static site (HTML/CSS/JS), deployed via Vercel from GitHub.\n\nNote: products, prices, reviews and legal details are dummy/placeholder content and must be replaced with real data before real trading.\n")
urls=["","shop.html","checkout.html","about.html","faq.html","track.html","kontakt.html","impressum.html","datenschutz.html","agb.html","widerruf.html","versand.html"]+[f"produkte/{p['slug']}.html" for p in PRODUCTS]
open("sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f"<url><loc>https://nexmontrixltd.online/{u}</loc></url>\n" for u in urls)+"</urlset>\n")
open("robots.txt","w").write("User-agent: *\nAllow: /\nSitemap: https://nexmontrixltd.online/sitemap.xml\n")
print("built", len(PRODUCTS), "products")
