import { put } from '@vercel/blob';

// Server-side catalog: prices are never trusted from the browser.
const CATALOG = {
  'vorratsdosen': ['Airtight Glass Storage Jars with Bamboo Lids – Set of 6', 24.99],
  'schneidebrett': ['Bamboo Cutting Board Set – 3 Sizes', 19.99],
  'aufbewahrungsboxen': ['Foldable Storage Boxes with Lids – Set of 4', 29.99],
  'trinkflasche': ['Stainless Steel Water Bottle 750 ml – Sage Green', 16.99],
  'reinigungstuecher': ['Microfiber Cleaning Cloths – Pack of 12', 12.99],
  'einkaufstaschen': ['Cotton Shopping Tote Bags – Set of 3', 14.99],
  'backmatte': ['Silicone Baking Mats – Set of 2', 13.99],
  'kleiderbuegel': ['Space-Saving Velvet Hangers – Set of 20', 17.99],
  'dinnerware': ['Ceramic Stoneware Dinner Set – 12 Pieces', 49.99],
  'towels': ['Luxury Cotton Towel Set – 6 Pieces', 34.99],
  'desk-organizer': ['Bamboo Desk Organizer with Drawer', 22.99],
  'lunch-bag': ['Insulated Lunch Bag – Leak-Proof, 10 L', 18.99],
};

const clean = (v, max = 200) => String(v ?? '').trim().slice(0, max);

export default async function handler(request) {
  if (request.method !== 'POST') {
    return Response.json({ error: 'Method not allowed' }, { status: 405 });
  }
  let body;
  try { body = await request.json(); } catch {
    return Response.json({ error: 'Invalid request' }, { status: 400 });
  }

  const customer = {
    firstName: clean(body.firstName, 60),
    lastName: clean(body.lastName, 60),
    street: clean(body.street, 160),
    postcode: clean(body.postcode, 20),
    city: clean(body.city, 80),
    country: clean(body.country, 60),
    email: clean(body.email, 120),
    phone: clean(body.phone, 40),
  };
  if (!customer.firstName || !customer.lastName || !customer.street ||
      !customer.postcode || !customer.city || !customer.country ||
      !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(customer.email)) {
    return Response.json({ error: 'Please complete all required fields with a valid email.' }, { status: 400 });
  }

  const cart = body.cart && typeof body.cart === 'object' ? body.cart : {};
  const items = [];
  let subtotal = 0;
  for (const [slug, qtyRaw] of Object.entries(cart)) {
    const entry = CATALOG[slug];
    const qty = Math.floor(Number(qtyRaw));
    if (!entry || !Number.isFinite(qty) || qty < 1 || qty > 99) continue;
    const lineTotal = +(entry[1] * qty).toFixed(2);
    items.push({ slug, name: entry[0], qty, unitPrice: entry[1], lineTotal });
    subtotal += lineTotal;
  }
  if (!items.length) {
    return Response.json({ error: 'Your cart is empty.' }, { status: 400 });
  }
  subtotal = +subtotal.toFixed(2);
  const discountCode = clean(body.discountCode, 30).toUpperCase();
  const discount = discountCode === 'WELCOME10' ? +(subtotal * 0.10).toFixed(2) : 0;
  const shipping = subtotal - discount >= 49 ? 0 : 4.99;
  const total = +(subtotal - discount + shipping).toFixed(2);

  const now = new Date();
  const orderId = 'NX-' + now.toISOString().slice(0, 10).replaceAll('-', '') + '-' +
    Math.random().toString(36).slice(2, 7).toUpperCase();
  const order = {
    orderId,
    date: now.toISOString(),
    status: 'New – awaiting payment (bank transfer)',
    customer,
    items,
    itemsText: items.map(i => `${i.qty} x ${i.name} (€${i.unitPrice.toFixed(2)})`).join('; '),
    subtotal, discountCode: discount ? discountCode : '', discount, shipping, total,
    currency: 'EUR',
  };

  try {
    await put(`orders/${orderId}.json`, JSON.stringify(order, null, 2), {
      access: 'private',
      contentType: 'application/json',
      addRandomSuffix: false,
    });
  } catch (e) {
    console.error('Order save failed', e);
    return Response.json({ error: 'We could not save your order. Please try again or email info@nexmontrixltd.online.' }, { status: 500 });
  }

  return Response.json({ ok: true, orderId, subtotal, discount, shipping, total });
}
