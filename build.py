import os, json, html
os.chdir(os.path.dirname(os.path.abspath(__file__)))

PRODUCTS=[
 dict(slug="vorratsdosen",name="Luftdichte Vorratsdosen mit Bambusdeckel – 6er-Set",cat="Küche",price=24.99,old=34.99,img="vorratsdosen.jpg",badge="Bestseller",desc="Sechs hochwertige Glas-Vorratsdosen mit luftdicht schließendem Bambusdeckel. Ideal für Pasta, Reis, Mehl, Müsli und Hülsenfrüchte – für eine aufgeräumte Küche und länger frische Lebensmittel.",features=["6 Dosen in praktischen Größen","Luftdichter Bambusdeckel mit Silikonring","Lebensmittelechtes, BPA-freies Glas","Platzsparend stapelbar"]),
 dict(slug="schneidebrett",name="Bambus Schneidebrett-Set – 3 Größen",cat="Küche",price=19.99,old=27.99,img="schneidebrett.jpg",badge="",desc="Drei stabile Schneidebretter aus nachhaltigem Bambus für Brot, Gemüse, Obst und Käse. Messerschonend, pflegeleicht und mit praktischem Griff zum Servieren.",features=["3 Bretter in unterschiedlichen Größen","Nachhaltiger, robuster Bambus","Messerschonende Oberfläche","Auch als Servierbrett geeignet"]),
 dict(slug="aufbewahrungsboxen",name="Faltbare Aufbewahrungsboxen mit Deckel – 4er-Set",cat="Ordnung",price=29.99,old=42.99,img="aufbewahrungsboxen.jpg",badge="Neu",desc="Vier faltbare Stoffboxen mit Deckel und Griffen für Kleidung, Spielzeug, Bettwäsche und mehr. Schaffen Ordnung im Schrank, Regal und Kinderzimmer.",features=["4 Boxen mit passendem Deckel","Faltbar und platzsparend verstaubar","Stabiler Stoff mit praktischen Griffen","Vielseitig in jedem Raum einsetzbar"]),
 dict(slug="trinkflasche",name="Edelstahl Trinkflasche 750 ml – Salbeigrün",cat="Unterwegs",price=16.99,old=22.99,img="trinkflasche.jpg",badge="",desc="Doppelwandige Edelstahl-Trinkflasche, die Getränke stundenlang kalt oder warm hält. Auslaufsicher, geschmacksneutral und perfekt für Büro, Sport und unterwegs.",features=["750 ml Fassungsvermögen","Hält bis zu 24 Std. kalt / 12 Std. warm","Auslaufsicherer Schraubverschluss","BPA-frei und geschmacksneutral"]),
 dict(slug="reinigungstuecher",name="Mikrofaser Reinigungstücher – 12er-Pack",cat="Haushalt",price=12.99,old=17.99,img="reinigungstuecher.jpg",badge="",desc="Zwölf saugstarke Mikrofasertücher für Küche, Bad, Fenster und Auto. Reinigen streifenfrei, sind waschbar und immer wieder verwendbar.",features=["12 Tücher in 4 Farben","Streifenfrei und fusselfrei","Maschinenwaschbar bis 60 °C","Für alle Oberflächen geeignet"]),
 dict(slug="einkaufstaschen",name="Baumwoll-Einkaufstaschen – 3er-Set",cat="Unterwegs",price=14.99,old=19.99,img="einkaufstaschen.jpg",badge="Nachhaltig",desc="Drei robuste Einkaufstaschen aus natürlicher Baumwolle mit langen Henkeln. Tragfähig, waschbar und die nachhaltige Alternative zur Plastiktüte.",features=["3 Taschen aus 100 % Baumwolle","Lange Henkel für die Schulter","Bis 15 kg belastbar","Waschbar und wiederverwendbar"]),
 dict(slug="backmatte",name="Silikon-Backmatten – 2er-Set",cat="Küche",price=13.99,old=18.99,img="backmatte.jpg",badge="",desc="Zwei wiederverwendbare Silikon-Backmatten statt Backpapier. Antihaftbeschichtet, hitzebeständig und leicht zu reinigen – für Croissants, Kekse und Pizza.",features=["2 Matten, passend für Standard-Bleche","Antihaft – kein Einfetten nötig","Hitzebeständig bis 230 °C","Spülmaschinengeeignet"]),
 dict(slug="kleiderbuegel",name="Samt-Kleiderbügel platzsparend – 20er-Set",cat="Ordnung",price=17.99,old=24.99,img="kleiderbuegel.jpg",badge="",desc="Zwanzig ultraflache Samt-Kleiderbügel, die Kleidung sicher halten und bis zu 50 % Platz im Schrank sparen. Für Hemden, Kleider, Blusen und Hosen.",features=["20 Bügel in Schwarz","Rutschfeste Samtoberfläche","Ultraflach – spart Schrankplatz","Drehbarer Metallhaken"]),
]

def eur(p): return f"{p:.2f}".replace(".",",")+" €"

HEAD="""<!DOCTYPE html><html lang="de"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | NEXMONTRIX</title>
<meta name="description" content="{desc}">
<link rel="icon" href="{root}favicon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Fraunces:wght@600;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}styles.css"></head><body>
<div class="topbar">Kostenloser Versand ab 49 € &nbsp;·&nbsp; Lieferung innerhalb Deutschlands in 2–4 Werktagen &nbsp;·&nbsp; 30 Tage Rückgaberecht</div>
<header><a class="logo" href="{root}index.html">NEX<span>MONTRIX</span></a>
<nav><a href="{root}index.html">Start</a><a href="{root}shop.html">Shop</a><a href="{root}index.html#vorteile">Vorteile</a><a href="{root}kontakt.html">Kontakt</a></nav>
<button class="cartbtn" onclick="openCart()">Warenkorb <span id="cartCount">0</span></button></header>
"""

FOOT="""<footer><div class="fgrid">
<div><div class="logo light">NEX<span>MONTRIX</span></div><p>Produkte für Küche, Haushalt und Ordnung – ausgewählt für den Alltag in Deutschland.</p></div>
<div><h4>Shop</h4><a href="{root}shop.html">Alle Produkte</a><a href="{root}shop.html">Küche</a><a href="{root}shop.html">Ordnung</a><a href="{root}shop.html">Haushalt</a></div>
<div><h4>Service</h4><a href="{root}versand.html">Versand &amp; Lieferung</a><a href="{root}widerruf.html">Widerrufsrecht</a><a href="{root}kontakt.html">Kontakt</a></div>
<div><h4>Rechtliches</h4><a href="{root}impressum.html">Impressum</a><a href="{root}datenschutz.html">Datenschutz</a><a href="{root}agb.html">AGB</a></div>
</div><div class="fbot">© 2026 NEXMONTRIX · Alle Preise inkl. gesetzlicher MwSt., zzgl. Versandkosten.</div></footer>
<div id="cartDrawer" class="drawer"><div class="dhead"><h3>Ihr Warenkorb</h3><button onclick="closeCart()">✕</button></div>
<div id="cartItems"></div><div class="dfoot"><div class="row"><span>Zwischensumme</span><b id="cartTotal">0,00 €</b></div>
<p class="small">zzgl. 4,99 € Versand · kostenlos ab 49 €</p>
<a class="btn full" href="{root}checkout.html">Zur Kasse</a></div></div>
<div id="overlay" onclick="closeCart()"></div><div id="toast"></div>
<script>const ROOT="{root}";</script><script src="{root}cart.js"></script></body></html>"""

def card(p,root=""):
    badge=f'<span class="badge">{p["badge"]}</span>' if p["badge"] else ""
    return f"""<article class="card">{badge}<a href="{root}produkte/{p['slug']}.html"><img src="{root}images/{p['img']}" alt="{html.escape(p['name'])}" loading="lazy"></a>
<div class="cbody"><span class="cat">{p['cat']}</span><h3><a href="{root}produkte/{p['slug']}.html">{p['name']}</a></h3>
<div class="stars">★★★★★ <span>4,8</span></div>
<div class="price">{eur(p['price'])} <s>{eur(p['old'])}</s></div><p class="small">inkl. MwSt., zzgl. Versand</p>
<button class="btn full" onclick="addToCart('{p['slug']}')">In den Warenkorb</button></div></article>"""

cards="\n".join(card(p) for p in PRODUCTS)
home=HEAD.format(title="Küche, Haushalt & Ordnung",desc="NEXMONTRIX – praktische Produkte für Küche, Haushalt und Ordnung. Versand innerhalb Deutschlands.",root="")+f"""
<section class="hero"><div><span class="eyebrow">Küche · Haushalt · Ordnung</span>
<h1>Ein Zuhause,<br>das einfach<br><em>funktioniert.</em></h1>
<p>Praktische Alltagsprodukte in geprüfter Qualität – ehrliche Preise, schneller Versand innerhalb Deutschlands und 30 Tage Rückgaberecht.</p>
<a class="btn big" href="shop.html">Jetzt entdecken</a> <a class="btn ghost big" href="#bestseller">Bestseller ansehen</a>
<div class="trust"><span>✓ Versand aus Deutschland</span><span>✓ 30 Tage Rückgabe</span><span>✓ Sichere Zahlung per Vorkasse</span></div></div>
<img src="images/vorratsdosen.jpg" alt="NEXMONTRIX Küche"></section>
<section class="cats"><a href="shop.html"><img src="images/schneidebrett.jpg"><span>Küche</span></a>
<a href="shop.html"><img src="images/aufbewahrungsboxen.jpg"><span>Ordnung</span></a>
<a href="shop.html"><img src="images/reinigungstuecher.jpg"><span>Haushalt</span></a>
<a href="shop.html"><img src="images/trinkflasche.jpg"><span>Unterwegs</span></a></section>
<section id="bestseller" class="wrap"><h2>Unsere Bestseller</h2><p class="sub">Die beliebtesten Produkte unserer Kundinnen und Kunden.</p><div class="grid">{cards}</div></section>
<section id="vorteile" class="benefits"><div><h3>🚚 Schneller Versand</h3><p>Lieferung innerhalb Deutschlands in 2–4 Werktagen. Kostenlos ab 49 € Bestellwert.</p></div>
<div><h3>↩️ 30 Tage Rückgabe</h3><p>Nicht überzeugt? Innerhalb von 30 Tagen einfach und unkompliziert zurücksenden.</p></div>
<div><h3>🛡️ Geprüfte Qualität</h3><p>Jedes Produkt wird vor dem Versand sorgfältig kontrolliert und sicher verpackt.</p></div>
<div><h3>✉️ Persönlicher Service</h3><p>Fragen zur Bestellung? Wir antworten in der Regel innerhalb von 24 Stunden.</p></div></section>
<section class="wrap reviews"><h2>Das sagen unsere Kunden</h2><div class="grid3">
<blockquote>★★★★★<p>„Die Vorratsdosen sind hochwertig verarbeitet und sehen in der Küche richtig gut aus. Lieferung war nach zwei Tagen da.“</p><b>Sabine M., München</b></blockquote>
<blockquote>★★★★★<p>„Endlich Ordnung im Kleiderschrank. Die Boxen sind stabil und der Preis ist fair. Klare Empfehlung.“</p><b>Jonas K., Hamburg</b></blockquote>
<blockquote>★★★★★<p>„Schneller Versand, gute Qualität, unkomplizierte Rückgabe bei einem Artikel. So muss Online-Shopping sein.“</p><b>Petra L., Köln</b></blockquote></div></section>
<section class="cta"><h2>Bereit für mehr Ordnung zu Hause?</h2><p>Entdecken Sie unsere Auswahl für Küche, Haushalt und Alltag.</p><a class="btn big light-btn" href="shop.html">Zum Shop</a></section>
"""+FOOT.format(root="")
open("index.html","w").write(home)

shop=HEAD.format(title="Shop",desc="Alle NEXMONTRIX Produkte für Küche, Haushalt und Ordnung.",root="")+f"""
<section class="wrap"><h1 class="page">Shop</h1><p class="sub">Alle Produkte auf einen Blick. Alle Preise inkl. MwSt., zzgl. 4,99 € Versand (kostenlos ab 49 €).</p>
<div class="filters"><button class="fbtn active" onclick="filterCat('Alle',this)">Alle</button><button class="fbtn" onclick="filterCat('Küche',this)">Küche</button><button class="fbtn" onclick="filterCat('Ordnung',this)">Ordnung</button><button class="fbtn" onclick="filterCat('Haushalt',this)">Haushalt</button><button class="fbtn" onclick="filterCat('Unterwegs',this)">Unterwegs</button></div>
<div class="grid" id="shopGrid">{cards}</div></section>
<script>const CATS={json.dumps({p['slug']:p['cat'] for p in PRODUCTS})};
function filterCat(c,btn){{document.querySelectorAll('.fbtn').forEach(b=>b.classList.remove('active'));btn.classList.add('active');
document.querySelectorAll('#shopGrid .card').forEach(card=>{{const slug=card.querySelector('button').getAttribute('onclick').match(/'([^']+)'/)[1];card.style.display=(c==='Alle'||CATS[slug]===c)?'':'none';}});}}</script>
"""+FOOT.format(root="")
open("shop.html","w").write(shop)

os.makedirs("produkte",exist_ok=True)
for p in PRODUCTS:
    rel="".join(card(q,root="../") for q in PRODUCTS if q["slug"]!=p["slug"])[:0]
    related=[q for q in PRODUCTS if q["cat"]==p["cat"] and q["slug"]!=p["slug"]] or [q for q in PRODUCTS if q["slug"]!=p["slug"]][:3]
    rel="".join(card(q,root="../") for q in related[:3])
    feats="".join(f"<li>✓ {f}</li>" for f in p["features"])
    page=HEAD.format(title=p["name"],desc=p["desc"],root="../")+f"""
<section class="wrap product"><div><img class="pimg" src="../images/{p['img']}" alt="{html.escape(p['name'])}"></div>
<div><span class="cat">{p['cat']}</span><h1>{p['name']}</h1><div class="stars">★★★★★ <span>4,8 · über 120 Bewertungen</span></div>
<div class="price big-price">{eur(p['price'])} <s>{eur(p['old'])}</s></div>
<p class="small">inkl. gesetzlicher MwSt., zzgl. <a href="../versand.html">Versandkosten</a> · <span class="stock">● Auf Lager</span> · Lieferzeit 2–4 Werktage</p>
<p>{p['desc']}</p><ul class="feats">{feats}</ul>
<label>Menge <select id="qty"><option>1</option><option>2</option><option>3</option><option>4</option><option>5</option></select></label>
<button class="btn big full" onclick="addToCart('{p['slug']}',parseInt(document.getElementById('qty').value))">In den Warenkorb</button>
<div class="trust col"><span>✓ Kostenloser Versand ab 49 €</span><span>✓ 30 Tage Rückgaberecht</span><span>✓ Zahlung per Vorkasse (Überweisung)</span></div>
</div></section>
<section class="wrap"><h2>Das könnte Ihnen auch gefallen</h2><div class="grid">{rel}</div></section>
"""+FOOT.format(root="../")
    open(f"produkte/{p['slug']}.html","w").write(page)

checkout=HEAD.format(title="Kasse",desc="Bestellung abschließen.",root="")+"""
<section class="wrap"><h1 class="page">Kasse</h1><div class="checkout">
<form id="coForm"><h3>Lieferadresse</h3>
<div class="frow"><input required placeholder="Vorname"><input required placeholder="Nachname"></div>
<input required placeholder="Straße und Hausnummer"><div class="frow"><input required placeholder="PLZ" pattern="[0-9]{5}"><input required placeholder="Ort"></div>
<input required type="email" placeholder="E-Mail-Adresse"><input placeholder="Telefon (optional)">
<h3>Zahlungsart</h3><label class="pay"><input type="radio" name="pay" checked> <b>Vorkasse (Banküberweisung)</b><br><span class="small">Sie erhalten unsere Bankverbindung per E-Mail. Der Versand erfolgt nach Zahlungseingang.</span></label>
<label class="check"><input type="checkbox" required> Ich habe die <a href="agb.html">AGB</a> und die <a href="widerruf.html">Widerrufsbelehrung</a> gelesen und akzeptiere sie.</label>
<button class="btn big full" type="submit">Kostenpflichtig bestellen</button></form>
<aside class="summary"><h3>Bestellübersicht</h3><div id="coItems"></div>
<div class="row"><span>Zwischensumme</span><b id="coSub">–</b></div>
<div class="row"><span>Versand</span><b id="coShip">–</b></div>
<div class="row total"><span>Gesamt (inkl. MwSt.)</span><b id="coTotal">–</b></div></aside></div>
<div id="coDone" class="done" style="display:none"><h2>Vielen Dank für Ihre Bestellung!</h2><p id="coMsg"></p><a class="btn" href="shop.html">Weiter einkaufen</a></div></section>
<script>document.addEventListener('DOMContentLoaded',renderCheckout);
document.getElementById('coForm').addEventListener('submit',e=>{e.preventDefault();
const nr='NX-'+Math.floor(100000+Math.random()*900000);
document.querySelector('.checkout').style.display='none';document.getElementById('coDone').style.display='block';
document.getElementById('coMsg').textContent='Ihre Bestellnummer lautet '+nr+'. Sie erhalten in Kürze eine E-Mail mit der Bestellbestätigung und unseren Bankdaten für die Überweisung.';
localStorage.removeItem('nx_cart');updateCount();});</script>
"""+FOOT.format(root="")
open("checkout.html","w").write(checkout)

PAGES={
"impressum":("Impressum","<p><b>NEXMONTRIX</b></p><p>E-Mail: info@nexmontrix.online</p><p>Die vollständigen Unternehmensangaben (Rechtsform, Anschrift, Vertretungsberechtigte und ggf. Umsatzsteuer-Identifikationsnummer) werden hier ergänzt.</p>"),
"datenschutz":("Datenschutzerklärung","<p>Der Schutz Ihrer Daten ist uns wichtig. Personenbezogene Daten, die Sie uns im Rahmen einer Bestellung oder Kontaktaufnahme übermitteln, verwenden wir ausschließlich zur Abwicklung Ihrer Bestellung bzw. zur Beantwortung Ihrer Anfrage.</p><p>Eine Weitergabe an Dritte erfolgt nur, soweit dies zur Vertragserfüllung erforderlich ist (z. B. an den Versanddienstleister). Sie haben jederzeit das Recht auf Auskunft, Berichtigung und Löschung Ihrer gespeicherten Daten. Wenden Sie sich hierzu an info@nexmontrix.online.</p>"),
"agb":("Allgemeine Geschäftsbedingungen","<h3>1. Geltungsbereich</h3><p>Diese AGB gelten für alle Bestellungen über nexmontrix.online.</p><h3>2. Vertragsschluss</h3><p>Die Darstellung der Produkte stellt kein bindendes Angebot dar. Mit dem Absenden der Bestellung geben Sie ein verbindliches Angebot ab. Der Vertrag kommt mit unserer Bestellbestätigung per E-Mail zustande.</p><h3>3. Preise und Zahlung</h3><p>Alle Preise verstehen sich inkl. gesetzlicher Mehrwertsteuer zzgl. Versandkosten. Die Zahlung erfolgt per Vorkasse (Banküberweisung).</p><h3>4. Lieferung</h3><p>Die Lieferung erfolgt innerhalb Deutschlands in der Regel in 2–4 Werktagen nach Zahlungseingang.</p><h3>5. Eigentumsvorbehalt</h3><p>Die Ware bleibt bis zur vollständigen Bezahlung unser Eigentum.</p>"),
"widerruf":("Widerrufsbelehrung","<p>Sie haben das Recht, binnen 30 Tagen ohne Angabe von Gründen diesen Vertrag zu widerrufen. Die Widerrufsfrist beträgt 30 Tage ab dem Tag, an dem Sie oder ein von Ihnen benannter Dritter die Waren in Besitz genommen haben.</p><p>Um Ihr Widerrufsrecht auszuüben, informieren Sie uns per E-Mail an info@nexmontrix.online über Ihren Entschluss, diesen Vertrag zu widerrufen. Zur Wahrung der Frist genügt die rechtzeitige Absendung der Mitteilung.</p><p>Wir erstatten alle Zahlungen einschließlich der Standard-Lieferkosten unverzüglich und spätestens binnen 14 Tagen ab Widerruf, sobald die Ware bei uns eingegangen ist.</p>"),
"versand":("Versand & Lieferung","<p>Wir liefern innerhalb Deutschlands. Die Versandkosten betragen pauschal <b>4,99 €</b> pro Bestellung. Ab einem Bestellwert von <b>49 €</b> ist der Versand <b>kostenlos</b>.</p><p>Die Lieferzeit beträgt in der Regel 2–4 Werktage nach Zahlungseingang. Nach dem Versand erhalten Sie eine E-Mail mit der Sendungsnummer zur Nachverfolgung.</p>"),
"kontakt":("Kontakt","<p>Haben Sie Fragen zu einem Produkt oder Ihrer Bestellung? Schreiben Sie uns:</p><p><b>E-Mail:</b> <a href=\"mailto:info@nexmontrix.online\">info@nexmontrix.online</a></p><p>Wir antworten in der Regel innerhalb von 24 Stunden an Werktagen.</p>"),
}
for slug,(title,body) in PAGES.items():
    open(slug+".html","w").write(HEAD.format(title=title,desc=title,root="")+f'<section class="wrap narrow"><h1 class="page">{title}</h1>{body}</section>'+FOOT.format(root=""))

open("favicon.svg","w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" rx="20" fill="#123524"/><text x="50" y="68" font-size="58" font-family="Georgia" fill="#e8c476" text-anchor="middle">N</text></svg>')

cart_js="const PRODUCTS="+json.dumps({p["slug"]:{"name":p["name"],"price":p["price"],"img":p["img"]} for p in PRODUCTS},ensure_ascii=False)+""";
function getCart(){try{return JSON.parse(localStorage.getItem('nx_cart')||'{}')}catch(e){return{}}}
function saveCart(c){localStorage.setItem('nx_cart',JSON.stringify(c));updateCount();renderCart();}
function eur(v){return v.toFixed(2).replace('.',',')+' €';}
function addToCart(slug,qty){qty=qty||1;const c=getCart();c[slug]=(c[slug]||0)+qty;saveCart(c);toast('Zum Warenkorb hinzugefügt ✓');openCart();}
function setQty(slug,q){const c=getCart();if(q<=0)delete c[slug];else c[slug]=q;saveCart(c);if(document.getElementById('coItems'))renderCheckout();}
function cartSum(){const c=getCart();return Object.keys(c).reduce((s,k)=>s+PRODUCTS[k].price*c[k],0);}
function updateCount(){const c=getCart();const n=Object.values(c).reduce((a,b)=>a+b,0);const el=document.getElementById('cartCount');if(el)el.textContent=n;}
function renderCart(){const c=getCart();const box=document.getElementById('cartItems');if(!box)return;
const keys=Object.keys(c);
box.innerHTML=keys.length?keys.map(k=>'<div class="citem"><img src="'+ROOT+'images/'+PRODUCTS[k].img+'"><div><b>'+PRODUCTS[k].name+'</b><div class="qty"><button onclick="setQty(\\''+k+'\\','+(c[k]-1)+')">−</button><span>'+c[k]+'</span><button onclick="setQty(\\''+k+'\\','+(c[k]+1)+')">+</button></div></div><b>'+eur(PRODUCTS[k].price*c[k])+'</b></div>').join(''):'<p class="small" style="padding:16px">Ihr Warenkorb ist leer.</p>';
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
"""
open("cart.js","w").write(cart_js)

open("vercel.json","w").write(json.dumps({"cleanUrls":True,"trailingSlash":False},indent=2))
open("README.md","w").write("# NEXMONTRIX Store\n\nGerman-market demo store for nexmontrix.online. Static site (HTML/CSS/JS), deployed via Vercel from GitHub.\n\nNote: products, prices, reviews and legal details are dummy/placeholder content and must be replaced with real data before real trading.\n")
print("built", len(PRODUCTS), "products")
