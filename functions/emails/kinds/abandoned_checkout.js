// Sent once by stripeWebhook checkout.session.expired, only with marketing consent.
"use strict";
const F = require("../format");
const Lay = require("../layout");
const O = require("../order-parts");

// step 1: an hour after the checkout was left; step 2: a day later, once (3 Dec 2026). The button opens the same cart
// again on any phone or computer (Stripe's recovery link, 30 days); in Christmas season it says the last day to order.
module.exports = function abandonedCheckout(data, { L }) {
  const order = data.order || {};
  const first = F.firstName(order.name || data.name);
  const url = F.safeUrl(data.checkoutUrl) || `${L.shop}?cart=open`;
  const count = O.magnetCount(order);
  const second = data.step === 2;
  let xmas = null;
  try { const c = require("../../delivery").christmas(); xmas = c && c.inTime ? c.short : null; } catch (e) { xmas = null; }
  return {
    subject: second ? "Your cart is still saved for you" : first ? `${first}, your magnets are still waiting` : "Your magnets are still waiting for you",
    preheader: count ? `We saved your ${F.plural(count, "magnet")}. Pick up right where you left off.` : "We saved your cart. Pick up right where you left off.",
    blocks: [
      second ? Lay.hero({
        eyebrow: "A quick reminder",
        title: "Your picks are saved for 30 days",
        lead: [first ? `Hi ${first}! ` : "", "Your cart is saved just as you left it. One tap and you're back at checkout, nothing to choose again."],
      }) : Lay.hero({
        eyebrow: "Saved for you",
        title: "Still thinking it over?",
        lead: [first ? `Hi ${first}! ` : "", "Your checkout timed out before it was finished, so nothing was charged. Your picks are right where you left them."],
      }),
      O.itemList(order, L),
      O.totals(order),
      ...(xmas ? [Lay.p([`Finish by ${xmas} and it arrives before Christmas.`], { center: true })] : []),
      Lay.buttons([{ href: url, label: "Return to checkout", variant: "honey" }], { full: true }),
      Lay.p(["Questions about sizes, frames or a big order? Just reply, we answer every email ourselves."], { muted: true, small: true, center: true }),
    ],
    reason: "You're getting this email because you started a checkout at littlehivehouse.com and agreed to hear from us.",
    marketing: true,
    unsubscribeUrl: data.unsubscribeUrl,
  };
};
