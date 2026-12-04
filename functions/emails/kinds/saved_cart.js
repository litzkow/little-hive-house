// Sent when someone taps "Email me this cart" in the cart (functions/savedcart.js): the cart they asked for, once.
"use strict";
const F = require("../format");
const Lay = require("../layout");
const O = require("../order-parts");

// The button opens the same cart on any phone or computer (30 days). Photo magnets stay on the device they were made
// on (the photos aren't uploaded until checkout), so the email says so when the cart had some.
module.exports = function savedCart(data, { L }) {
  const order = data.order || {};
  const url = F.safeUrl(data.cartUrl) || `${L.shop}?cart=open`;
  let xmas = null;
  try { const c = require("../../delivery").christmas(); xmas = c && c.inTime ? c.short : null; } catch (e) { xmas = null; }
  return {
    subject: "Your Little Hive House cart",
    preheader: "Your cart, saved for 30 days.",
    blocks: [
      Lay.hero({ eyebrow: "Saved for you", title: "Here's your cart", lead: ["Pick up right where you left off, on any phone or computer. Your cart is saved for 30 days."] }),
      O.itemList(order, L),
      O.totals(order),
      ...(data.photos ? [Lay.p(["Your photo magnets stay on the phone or computer where you made them."], { muted: true, small: true, center: true })] : []),
      ...(xmas ? [Lay.p([`Finish by ${xmas} and it arrives before Christmas.`], { center: true })] : []),
      Lay.buttons([{ href: url, label: "Open my cart", variant: "honey" }], { full: true }),
      Lay.p(["Questions about sizes, frames or a big order? Just reply, we answer every email ourselves."], { muted: true, small: true, center: true }),
    ],
    reason: "You're getting this email because you asked us to send you your cart at littlehivehouse.com.",
  };
};
