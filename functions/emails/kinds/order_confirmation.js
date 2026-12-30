// Sent when Stripe confirms payment (stripeWebhook checkout.session.completed).
"use strict";
const F = require("../format");
const Lay = require("../layout");
const O = require("../order-parts");
const { tx } = require("../i18n");

module.exports = function orderConfirmation(data, { L }) {
  const order = data.order || {};
  const id = O.orderId(data);
  const num = F.line(order.number, 30);
  const first = F.firstName(order.name || (order.shipping && order.shipping.name));
  const count = O.magnetCount(order);
  const hasPackage = O.items(order).some((i) => i.kind === "package");
  const hasPhotos = O.items(order).some((i) => i.kind === "photos");
  const placed = F.fmtDate(order.paidAt || order.createdAt);
  // Guests (uid === null) have no account page; the backend may omit uid, then both buttons show.
  const viewUrl = order.uid === null || !id ? "" : L.order(id);
  const held = !!(order.payment && order.payment.state === "authorized");     // charge on ship
  const country = String((order.shipping && order.shipping.address && order.shipping.address.country) || "US").toUpperCase();
  const eta = O.items(order).some((i) => i.kind !== "package") ? F.arrival(order.paidAt || order.createdAt || new Date(), { country }) : "";
  const etaBox = eta || hasPackage ? Lay.box(
    `${Lay.label("Estimated arrival")}${Lay.bodyText(eta ? `<strong style="font-weight:600">${F.esc(tx(eta))}</strong>` : "About 1 to 2 weeks after you approve the proof", { size: 18, lh: 26 })}` +
    Lay.bodyText(F.esc(eta && hasPackage ? "Your big-order package ships 3 to 5 business days after you approve the proof." : country === "CA" ? "Canadian orders travel with USPS international and usually take 1 to 3 weeks." : "Made by hand in 1 to 2 business days, then 2 to 5 business days with USPS."), { size: 14, lh: 21, muted: true, margin: "6px 0 0" }),
    tx(`Estimated arrival: ${eta || "about 1 to 2 weeks after you approve the proof"}`), "honey", { pad: "18px 22px" }) : null;

  const paperOnly = O.items(order).length > 0 && O.items(order).every((i) => i.kind === "paper");
  const next = [
    hasPackage
      ? { title: "We send you a proof", body: "Within 1 business day we'll email you to collect your names, date, logo or photos, then send a proof to approve before anything is printed." }
      : { title: "We make them by hand", body: paperOnly ? "We print, laminate and cut everything by hand. That takes 1 to 2 business days." : hasPhotos ? "We print your photos, frame them and press every magnet by hand. That takes 1 to 2 business days." : "We print and press every magnet by hand. That takes 1 to 2 business days." },
    order.pricing && order.pricing.letter ? { title: "We mail it to you", body: "We email you when it's in the mail. It goes by letter mail, so there is no tracking number." } :
    { title: "We ship them to you", body: held ? "Your card is charged when your order ships, and you get an email with your tracking number the moment it leaves the hive." : "You'll get an email with your tracking number the moment they leave the hive." },
    paperOnly ? { title: "Happy reading", body: "Open a good book, find your page and enjoy. Tag us on Instagram if you share a photo, we love seeing them." } : { title: "Fridge time", body: "Unwrap, stick, smile. Tag us on Instagram if you share a photo, we love seeing them." },
  ];

  const files = Array.isArray(order.files) ? order.files.filter((f) => f && /^https:\/\//.test(String(f.url || ""))) : [];
  const digital = !!order.digitalOnly;
  const filesBox = files.length ? Lay.box(
    `${Lay.label(files.length > 1 ? "Your design files" : "Your design file")}` +
    Lay.bodyText(F.esc(digital ? "Here it is, in high resolution, ready to use. Save it to your phone or computer." : "A gift with your magnets: your design in high resolution, to use online too."), { size: 15, lh: 22 }) +
    Lay.buttons(files.slice(0, 5).map((f) => ({ href: f.url, label: files.length > 1 ? `Download: ${F.line(f.title, 40)}` : "Download your design", variant: "honey" }))),
    `Your design file: ${files.map((f) => f.url).join(" ")}`, "honey", { pad: "18px 22px" }) : null;
  if (digital) {
    return {
      subject: num ? `Your design file is ready · Order ${num}` : "Your design file is ready",
      preheader: "Your design in high resolution, ready to download.",
      blocks: [
        Lay.hero({ eyebrow: num ? `Order ${num}` : "Order confirmed", title: first ? `Thank you, ${first}!` : "Thank you for your order!", lead: ["Your design file is ready. Download it below."] }),
        filesBox,
        Lay.h2("Your order"),
        O.itemList(order, L),
        O.totals(order),
        Lay.p(["Want it on the fridge too? Order magnets with the same design anytime on ", { a: "our site", href: L.shop || "https://littlehivehouse.com/business.html" }, "."], { muted: true, small: true }),
        Lay.p(["Any trouble with the file? Just reply to this email."], { muted: true, small: true }),
      ],
      reason: "You're getting this email because you placed an order at littlehivehouse.com.",
    };
  }

  const cols = [O.addressColumn(order)];
  const contact = [F.line(order.email, 120), F.line(order.shipping && order.shipping.phone, 30)].filter(Boolean);
  if (contact.length) cols.push({ label: "Contact", html: Lay.bodyText(contact.map(F.esc).join("<br>"), { size: 15, lh: 23 }), text: contact.join("\n") });

  return {
    subject: num ? `Thank you! Order ${num} is confirmed` : "Thank you! Your order is confirmed",
    preheader: `${F.plural(count, "magnet")} coming your way. We'll start making them by hand right away.`,
    blocks: [
      Lay.hero({
        eyebrow: num ? `Order ${num}` : "Order confirmed",
        title: first ? `Thank you, ${first}!` : "Thank you for your order!",
        lead: ["Your order is in and our hands are already itching to start. ", count ? `Here's everything that's coming your way${placed ? `, ordered ${placed}` : ""}.` : ""],
      }),
      Lay.progress(0),
      etaBox,
      filesBox,
      Lay.h2("Your order"),
      O.itemList(order, L),
      O.totals(order),
      held ? Lay.p(["Your card is authorized for this amount but not charged yet. We charge it only when your order ships."], { muted: true, small: true }) : null,
      O.giftMessage(order.giftMessage),
      Lay.columns(cols),
      order.notes ? Lay.p([{ b: "Your note to us: " }, F.line(order.notes, 400)], { muted: true, small: true }) : null,
      Lay.h2("What happens next"),
      Lay.steps(next),
      Lay.p(["Shipping times, costs and what to do if a package is late: ", { a: "our shipping page", href: L.shipping }, "."], { muted: true, small: true }),
      Lay.buttons([
        viewUrl ? { href: viewUrl, label: "View your order", variant: "honey" } : null,
        { href: L.track(num), label: viewUrl ? "Track it" : "Track your order", variant: viewUrl ? "ghost" : "honey" },
      ]),
      // the photos can be swapped or removed on the site until the order is being made (functions/photoswap.js)
      hasPhotos ? Lay.p(["Sent the wrong photo, or the same one twice? You can swap or remove photos until we start making your order:", " ", { a: "change your photos", href: `${L.track(num)}#photos` }, "."], { muted: true, small: true }) : null,
      Lay.p(["Need to change something? Reply to this email as soon as you can and we'll do our best to catch it before your magnets go to print."], { muted: true, small: true }),
    ],
    reason: "You're getting this email because you placed an order at littlehivehouse.com.",
  };
};
