import { list, get } from '@vercel/blob';
import ExcelJS from 'exceljs';

// Admin-only: list orders as JSON, or download them as an Excel (.xlsx) file.
// Usage: /api/orders?key=ADMIN_KEY            -> JSON list
//        /api/orders?key=ADMIN_KEY&format=xlsx -> Excel download
export default async function handler(request) {
  const url = new URL(request.url);
  const key = url.searchParams.get('key') || '';
  if (!process.env.ADMIN_KEY || key !== process.env.ADMIN_KEY) {
    return Response.json({ error: 'Unauthorized' }, { status: 401 });
  }

  const { blobs } = await list({ prefix: 'orders/', limit: 1000 });
  const orders = [];
  for (const blob of blobs) {
    if (!blob.pathname.endsWith('.json')) continue;
    try {
      const file = await get(blob.pathname, { access: 'private' });
      if (!file) continue;
      orders.push(JSON.parse(await new Response(file.stream).text()));
    } catch (e) { console.error('Skip unreadable order', blob.pathname, e); }
  }
  orders.sort((a, b) => String(b.date).localeCompare(String(a.date)));

  if (url.searchParams.get('format') !== 'xlsx') {
    return Response.json({ count: orders.length, orders });
  }

  const wb = new ExcelJS.Workbook();
  const ws = wb.addWorksheet('Orders');
  ws.columns = [
    { header: 'Order ID', key: 'orderId', width: 24 },
    { header: 'Date', key: 'date', width: 22 },
    { header: 'Status', key: 'status', width: 34 },
    { header: 'Customer Name', key: 'name', width: 24 },
    { header: 'Email', key: 'email', width: 30 },
    { header: 'Phone', key: 'phone', width: 18 },
    { header: 'Street', key: 'street', width: 34 },
    { header: 'Postcode', key: 'postcode', width: 12 },
    { header: 'City', key: 'city', width: 18 },
    { header: 'Country', key: 'country', width: 16 },
    { header: 'Items Ordered', key: 'itemsText', width: 70 },
    { header: 'Subtotal (€)', key: 'subtotal', width: 14 },
    { header: 'Discount Code', key: 'discountCode', width: 14 },
    { header: 'Discount (€)', key: 'discount', width: 14 },
    { header: 'Shipping (€)', key: 'shipping', width: 14 },
    { header: 'Total (€)', key: 'total', width: 14 },
  ];
  ws.getRow(1).font = { bold: true };
  ws.getRow(1).fill = { type: 'pattern', pattern: 'solid', fgColor: { argb: 'FFE8C476' } };
  for (const o of orders) {
    ws.addRow({
      orderId: o.orderId,
      date: String(o.date || '').replace('T', ' ').slice(0, 19),
      status: o.status,
      name: `${o.customer?.firstName || ''} ${o.customer?.lastName || ''}`.trim(),
      email: o.customer?.email || '',
      phone: o.customer?.phone || '',
      street: o.customer?.street || '',
      postcode: o.customer?.postcode || '',
      city: o.customer?.city || '',
      country: o.customer?.country || '',
      itemsText: o.itemsText || '',
      subtotal: o.subtotal, discountCode: o.discountCode || '',
      discount: o.discount, shipping: o.shipping, total: o.total,
    });
  }
  ws.autoFilter = { from: 'A1', to: 'P1' };
  ws.freezePanes = [{ state: 'frozen', ySplit: 1 }];

  const buffer = await wb.xlsx.writeBuffer();
  return new Response(buffer, {
    headers: {
      'Content-Type': 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
      'Content-Disposition': 'attachment; filename="nexmontrix-orders.xlsx"',
    },
  });
}
