"use strict";
/* Collections taken off every store (Etsy, TikTok Shop, Amazon) but kept in etsy-listings.json, so their numbers and
   old orders still make sense. 9 Dec 2026 (Thiago): the older colored place magnets ("places": USA Places Retro and
   Classic, "world": World Places Retro and Classic) come off everywhere; the new painted posters stay
   (places-painted, world-painted). On the stores they were taken off sale (Etsy inactive, TikTok deactivated, Amazon
   stock 0), not deleted. */
const OFF_STORES = new Set(["places", "world"]);
const isOff = (l) => !!l && OFF_STORES.has(l.id);
module.exports = { OFF_STORES, isOff };
