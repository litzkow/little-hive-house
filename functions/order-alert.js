"use strict";
/* A new order from a sales channel that is not the site checkout (Etsy, TikTok Shop, and Amazon when it comes): the
   owners hear about it the same way as a site order, one email to the shop and, through mail.send, a notification on
   every owner's phone (push.js). The buyer gets nothing from us. Never throws: an alert must not stop an import.
   (The site checkout sends its own, with the print sheet: checkout.js.) A new channel's importer calls this once per
   order it creates, right after saving it. */
const { mailAdmin } = require("./config");

async function newOrderAlert(id, order, source) {
  try {
    const O = require("./orders");
    return await require("./mail").send({ to: mailAdmin(), kind: "admin_new_order", data: { order: { id, ...O.emailOrder(id, order), source } } });
  } catch (e) {
    console.warn(`[order-alert] ${source} ${id}`, e && e.message);
    // the email failed in a way mail.send didn't catch: the phones still have to hear about it
    try { await require("./push").notifyAdmins("admin_new_order", { order: { id, ...order, source } }); } catch (x) { /* never blocks */ }
    return null;
  }
}

module.exports = { newOrderAlert };
