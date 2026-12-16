"use strict";
/* Georgia's 159 counties and the code each has on the Sales & Use Tax return (ST-3): alphabetical, 001 to 159.
   Inside the city of Atlanta the return uses its own codes: 060A (Fulton) and 044A (DeKalb). */
const NAMES = ("Appling|Atkinson|Bacon|Baker|Baldwin|Banks|Barrow|Bartow|Ben Hill|Berrien|Bibb|Bleckley|Brantley|Brooks|Bryan|Bulloch|Burke|Butts|" +
  "Calhoun|Camden|Candler|Carroll|Catoosa|Charlton|Chatham|Chattahoochee|Chattooga|Cherokee|Clarke|Clay|Clayton|Clinch|Cobb|Coffee|Colquitt|Columbia|Cook|Coweta|Crawford|Crisp|" +
  "Dade|Dawson|Decatur|DeKalb|Dodge|Dooly|Dougherty|Douglas|Early|Echols|Effingham|Elbert|Emanuel|Evans|Fannin|Fayette|Floyd|Forsyth|Franklin|Fulton|" +
  "Gilmer|Glascock|Glynn|Gordon|Grady|Greene|Gwinnett|Habersham|Hall|Hancock|Haralson|Harris|Hart|Heard|Henry|Houston|Irwin|Jackson|Jasper|Jeff Davis|Jefferson|Jenkins|Johnson|Jones|" +
  "Lamar|Lanier|Laurens|Lee|Liberty|Lincoln|Long|Lowndes|Lumpkin|Macon|Madison|Marion|McDuffie|McIntosh|Meriwether|Miller|Mitchell|Monroe|Montgomery|Morgan|Murray|Muscogee|" +
  "Newton|Oconee|Oglethorpe|Paulding|Peach|Pickens|Pierce|Pike|Polk|Pulaski|Putnam|Quitman|Rabun|Randolph|Richmond|Rockdale|Schley|Screven|Seminole|Spalding|Stephens|Stewart|Sumter|" +
  "Talbot|Taliaferro|Tattnall|Taylor|Telfair|Terrell|Thomas|Tift|Toombs|Towns|Treutlen|Troup|Turner|Twiggs|Union|Upson|Walker|Walton|Ware|Warren|Washington|Wayne|Webster|Wheeler|White|Whitfield|Wilcox|Wilkes|Wilkinson|Worth").split("|");

const key = (s) => String(s || "").toLowerCase().replace(/\bcounty\b/g, "").replace(/[^a-z]/g, "");
const CODE = new Map(NAMES.map((n, i) => [key(n), { name: n, code: String(i + 1).padStart(3, "0") }]));

/** {name, code} of a county as Stripe writes it ("CHEROKEE", "Cherokee County"), or null. */
function county(name, inAtlanta = false) {
  const c = CODE.get(key(name));
  if (!c) return null;
  return inAtlanta && (c.name === "Fulton" || c.name === "DeKalb") ? { name: `${c.name} (Atlanta)`, code: `${c.code}A` } : { ...c };
}

module.exports = { NAMES, county };
